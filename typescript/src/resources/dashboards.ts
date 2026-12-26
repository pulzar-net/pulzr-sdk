import type { Answer } from '../core.js';
import type { Core } from '../core.js';

/** A panel's place: x and w across 24 columns, y and h in rows. */
export interface BoardPlace { x: number; y: number; w: number; h: number }

export interface BoardSeries {
  /** The field (or `__lo`/`__hi` for a band's edges). */
  name: string;
  /** The board's display name for it. */
  label: string;
  band?: 'lo' | 'hi';
  /** One value per `t`, after the query's scale and offset. */
  values?: Array<number | null>;
  /** The newest value, when it was read (epoch seconds) and since when it has held. */
  now?: { value: number | null; at: number | null; since: number | null };
}

export interface BoardQuery { t: number[]; series: BoardSeries[] }

export interface BoardPanel {
  key: string;
  kind: string;
  title: string;
  layout: BoardPlace;
  /** The panel plugin's own options (format, mappings, querySettings…). */
  spec: Record<string, any>;
  queries: BoardQuery[];
  /** Set when a query could not be answered; `queries` is then empty. */
  error?: string;
}

/** A board with its data, bound to devices and carrying none of their ids:
 *  what `renderBoard` (`@pulzr/sdk/board`) draws. The Python SDK's
 *  `dashboards.resolve` gives the same shape. */
export interface ResolvedBoard {
  title: string | null;
  duration: string;
  panels: BoardPanel[];
  /** Set by a host serving an older copy after a failed refresh. */
  stale?: boolean;
  /** Set by a host whose devices have stopped reporting: the board is drawn
   *  as its panels' outlines under this notice, with no data. A host sends
   *  the panels with empty `queries` then, so nothing old is shown. */
  offline?: BoardNotice;
}

/** What `renderBoard` says over a board that has no live data. */
export interface BoardNotice {
  title?: string;
  text?: string;
}

export type TypeBoard = NonNullable<Answer<'/api/v1/device-types/{deviceTypeId}/dashboards', 'get'>['result']>[number];

const FIELD_QUERY = 'PulzrFieldQuery';
// The datasource's own options, applied here rather than sent to net-api.
const LOCAL = new Set(['names', 'scale', 'offset', 'datasource', 'positions', 'devices']);
const epoch = (iso: string) => Math.floor(Date.parse(iso) / 1000);

/** Each panel's grid place by key, from a Perses spec's layouts. */
export function layoutOf(spec: Record<string, any>): Record<string, BoardPlace> {
  const out: Record<string, BoardPlace> = {};
  for (const layout of spec.layouts ?? []) {
    for (const item of layout?.spec?.items ?? []) {
      const key = String(item?.content?.$ref ?? '').split('/').pop() ?? '';
      out[key] ??= { x: item.x ?? 0, y: item.y ?? 0, w: item.width ?? 24, h: item.height ?? 6 };
    }
  }
  return out;
}

/** net-api's answer with the query's names, scale and offset applied. */
export function seriesOf(query: Record<string, any>, got: Record<string, any>, keepValues: boolean): BoardQuery {
  const names: Record<string, string> = query.names ?? {};
  const { scale, offset } = query;
  const conv = (v: unknown) => typeof v !== 'number' || !(scale || offset) ? (v as number | null) : Math.round((v * (scale || 1) + (offset || 0)) * 1e4) / 1e4;
  const points: Array<Record<string, any>> = got.series ?? [];
  const latest: Record<string, any> = got.latest ?? {};
  const keys: Array<[string, 'lo' | 'hi' | null]> = (got.keys ?? []).map((k: string) => [k, null]);
  if (got.band) keys.push(['__lo', 'lo'], ['__hi', 'hi']);
  const series = keys.map(([key, band]) => {
    const s: BoardSeries = { name: key, label: names[key] ?? key };
    if (band) s.band = band;
    if (keepValues || band) s.values = points.map((p) => conv(p[key] ?? null));
    const now = latest[key];
    if (now) s.now = { value: conv(now.value ?? null), at: now.time ? epoch(now.time) : null, since: now.since ? epoch(now.since) : null };
    return s;
  });
  return { t: keepValues || got.band ? points.map((p) => epoch(p.t)) : [], series };
}

export class Dashboards {
  constructor(private readonly core: Core) {}

  /** The boards a device type's package ships. */
  async forDeviceType(deviceTypeId: string, opts: { signal?: AbortSignal } = {}): Promise<Answer<'/api/v1/device-types/{deviceTypeId}/dashboards', 'get'>['result']> {
    const page = await this.core.call('get', '/api/v1/device-types/{deviceTypeId}/dashboards', { deviceTypeId }, opts);
    return page.result;
  }

  /** The spec of board `name` (its file name in the package, e.g. `live`) of
   *  a device's type; its first board without a name. Device types: Read. */
  async forDevice(devEui: string, name?: string, opts: { signal?: AbortSignal } = {}): Promise<Record<string, any>> {
    const detail = await this.core.call('get', '/api/v1/data/devices/{devEui}', { devEui }, opts);
    const ipType = detail.ip?.deviceTypeId;
    const typeId = (typeof ipType === 'string' ? ipType : undefined) ?? detail.deviceType?.id;
    if (!typeId) throw new Error(`Pulzr names no device type for ${devEui}`);
    const board = (await this.forDeviceType(typeId, opts)).find((b) => name === undefined || b.name === name);
    if (!board?.spec) throw new Error(`the device type of ${devEui} has no board ${name ?? ''}`.trim());
    return board.spec;
  }

  /** A board with its data: each panel (or only those keyed in `panels`)
   *  with its field queries answered for `devices` over `duration` (the
   *  board's own, else 24h). */
  async resolve(
    spec: Record<string, any>,
    devices: string[],
    options: { panels?: string[]; duration?: string; signal?: AbortSignal } = {},
  ): Promise<ResolvedBoard> {
    const duration: string = options.duration ?? spec.duration ?? '24h';
    const places = layoutOf(spec);
    const all: Record<string, any> = spec.panels ?? {};
    let bottom = Math.max(0, ...Object.values(places).map((p) => p.y + p.h));
    for (const key of Object.keys(all)) {
      if (!places[key]) { places[key] = { x: 0, y: bottom, w: 24, h: 6 }; bottom += 6; }   // under the laid-out panels
    }
    const keys = options.panels ?? Object.keys(all).sort((a, b) => (places[a]!.y - places[b]!.y) || (places[a]!.x - places[b]!.x));
    const panels: BoardPanel[] = [];
    const jobs: Array<Promise<void>> = [];
    for (const key of keys) {
      const panel = all[key]?.spec;
      if (!panel) continue;
      const kind: string = panel.plugin?.kind;
      const opts: Record<string, any> = panel.plugin?.spec ?? {};
      const timeseries = kind === 'PulzrTimeSeriesChart';
      const keep = timeseries || Boolean(opts.sparkline);
      const item: BoardPanel = { key, kind, title: panel.display?.name ?? '', layout: places[key]!, spec: opts, queries: [] };
      (panel.queries ?? []).forEach((q: any, i: number) => {
        const plugin = q?.spec?.plugin ?? {};
        if (plugin.kind !== FIELD_QUERY) { item.error = `${plugin.kind} queries are not resolved here`; return; }
        const query = plugin.spec ?? {};
        const body = {
          query: { ...Object.fromEntries(Object.entries(query).filter(([k]) => !LOCAL.has(k))), devices },
          timeRange: { from: `now-${duration}` }, latest: !timeseries,
        };
        jobs.push(this.core.call('post', '/api/v1/data/query', undefined, { body, signal: options.signal })
          .then((got) => { item.queries[i] = seriesOf(query, got ?? {}, keep); })
          .catch((e: unknown) => { item.error = String((e as Error)?.message ?? e).slice(0, 200); }));
      });
      panels.push(item);
    }
    await Promise.all(jobs);
    for (const p of panels) if (p.error) p.queries = [];
    return { title: spec.display?.name ?? null, duration, panels };
  }

  /** `forDevice` and `resolve` in one: board `name` of a device's type, with its data for that device. */
  async deviceBoard(devEui: string, name?: string, options: { panels?: string[]; duration?: string; signal?: AbortSignal } = {}): Promise<ResolvedBoard> {
    return this.resolve(await this.forDevice(devEui, name, { signal: options.signal }), [devEui], options);
  }
}
