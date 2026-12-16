/**
 * `@pulzr/sdk/board`: draw a resolved board (`dashboards.resolve`, in either
 * SDK) into a page, in the board's own layout and the page's own look.
 *
 *     import { renderBoard } from '@pulzr/sdk/board';
 *     import '@pulzr/sdk/board.css';
 *     renderBoard(document.querySelector('#shed'), board, { uPlot, timeZone: 'America/New_York' });
 *
 * The board's grid (24 columns, rows of --pz-row) is kept, with the panels
 * left out (unknown kinds, `skip`, errors) taken out of it: what remains of a
 * row widens to fill it and rows close up. Narrow containers stack.
 *
 * The look is CSS: every color, font, radius and gap is a `--pz-*` custom
 * property (board.css lists them with light and dark defaults) and every part
 * a `pz-*` class, so a site reskins a board by setting its own values.
 * Charts read the same properties when drawn. A kind can be drawn by the host
 * instead, with `renderers`.
 *
 * Drawn: PulzrTimeSeriesChart (lines, a query's band, on/off series shaded
 * where querySettings say display: "shade"), StatChart, PulzrGaugePanel,
 * PulzrStatePanel, Table and PulzrEmbedPanel. Charts need uPlot (`options.uPlot`
 * or a global one); without it they are left out.
 *
 * Nothing here imports the client, so this module runs on its own in a page.
 */
import type { BoardNotice, BoardPanel, BoardPlace, BoardSeries, ResolvedBoard } from './resources/dashboards.js';

export type { BoardNotice, BoardPanel, BoardPlace, BoardSeries, ResolvedBoard } from './resources/dashboards.js';

/** Draws one panel's body; return false to leave the panel out. */
export type PanelRenderer = (panel: BoardPanel, body: HTMLElement, ctx: RenderContext) => void | false;

export interface RenderOptions {
  /** The uPlot constructor; `globalThis.uPlot` when not given. */
  uPlot?: any;
  /** IANA zone for chart times; the browser's own when not given. */
  timeZone?: string;
  /** Panel keys or kinds to leave out. */
  skip?: string[];
  /** Panel keys or kinds to keep, all others left out. */
  only?: string[];
  /** Draw a kind (or a panel key) yourself. */
  renderers?: Record<string, PanelRenderer>;
}

export interface RenderContext {
  /** A --pz-* property's value on the board, e.g. css('--pz-ink'). */
  css(name: string): string;
  /** A board color, a token (success, info, warning, error, neutral, accent) or a CSS color. */
  color(c: string | undefined): string;
  /** The nth series color. */
  series(i: number): string;
  /** Called on destroy: stop observers, destroy charts. */
  cleanup(fn: () => void): void;
  options: RenderOptions;
}

export interface BoardHandle { destroy(): void }

const COLUMNS = 24;
const live = new WeakMap<HTMLElement, BoardHandle>();
const TOKENS = ['success', 'info', 'primary', 'warning', 'error', 'neutral', 'accent'];
const UNITS: Record<string, string> = {
  percent: '%', 'percent-decimal': '%', celsius: '°C', fahrenheit: '°F',
  seconds: ' s', minutes: ' min', hours: ' h', days: ' d', watts: ' W', volts: ' V',
};
const DASHES: Record<string, number[]> = { dashed: [6, 4], dotted: [2, 3] };

function el<K extends keyof HTMLElementTagNameMap>(tag: K, cls?: string | null, text?: string | null): HTMLElementTagNameMap[K] {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text != null) e.textContent = text;
  return e;
}
function svg(tag: string, attrs: Record<string, string | number>): SVGElement {
  const e = document.createElementNS('http://www.w3.org/2000/svg', tag);
  for (const k in attrs) e.setAttribute(k, String(attrs[k]));
  return e;
}
const dot = (c: string) => { const e = el('span', 'pz-dot'); e.style.background = c; return e; };
const ago = (s: number) => s < 90 ? `${Math.round(s)} s` : s < 5400 ? `${Math.round(s / 60)} min` : s < 172800 ? `${Math.round(s / 3600)} h` : `${Math.round(s / 86400)} d`;
const unitOf = (f?: Record<string, any>) => UNITS[f?.unit ?? ''] ?? '';

/** A value as the panel's format says: decimals, unit, percent-decimal ×100. */
export function formatValue(v: unknown, f: Record<string, any> = {}): string {
  if (typeof v !== 'number' || Number.isNaN(v)) return '–';
  const n = f.unit === 'percent-decimal' ? v * 100 : v;
  const d = f.decimalPlaces ?? (Math.abs(n) >= 100 ? 0 : 1);
  return n.toFixed(d) + unitOf(f);
}

function lastOf(s: BoardSeries): number | null {
  if (s.now && s.now.value != null) return s.now.value;
  const vs = s.values ?? [];
  for (let i = vs.length - 1; i >= 0; i--) if (vs[i] != null) return vs[i]!;
  return null;
}
const lines = (p: BoardPanel) => p.queries.flatMap((q) => q.series.filter((s) => !s.band));
function bandOf(p: BoardPanel): [number, number] | null {
  for (const q of p.queries) {
    const lo = q.series.find((s) => s.band === 'lo'), hi = q.series.find((s) => s.band === 'hi');
    const a = lo && lastOf(lo), b = hi && lastOf(hi);
    if (a != null && b != null) return [Math.min(a, b), Math.max(a, b)];
  }
  return null;
}
function alpha(c: string, a: number): string {
  const m = /^#([0-9a-f]{6})$/i.exec(c.trim());
  if (m) return `rgba(${[0, 2, 4].map((i) => parseInt(m[1]!.slice(i, i + 2), 16)).join(',')},${a})`;
  return `color-mix(in srgb, ${c} ${Math.round(a * 100)}%, transparent)`;
}

/* Perses value mappings (StatChart) and cell conditions (Table): the first that matches. */
function mapped(v: number | null, mappings: any[] = []): Record<string, any> | null {
  for (const m of mappings) {
    const s = m.spec ?? {};
    if (m.kind === 'Value' && v != null && String(s.value) === String(v)) return s.result;
    if (m.kind === 'Range' && v != null && (s.from == null || v >= s.from) && (s.to == null || v <= s.to)) return s.result;
    if (m.kind === 'Misc' && s.value === 'null' && v == null) return s.result;
  }
  return null;
}
function cellFor(v: unknown, settings: any[] = []): Record<string, any> | undefined {
  return settings.find(({ condition: c = {} }) => {
    const s = c.spec ?? {};
    if (c.kind === 'Value') return v != null && String(s.value) === String(v);
    if (c.kind === 'Range') return typeof v === 'number' && (s.min == null || v >= s.min) && (s.max == null || v <= s.max);
    if (c.kind === 'Regex') { try { return v != null && new RegExp(s.expr).test(String(v)); } catch { return false; } }
    if (c.kind === 'Misc') return ({ null: v == null, empty: v == null || v === '', NaN: Number.isNaN(v), true: v === 1 || v === true, false: v === 0 || v === false } as Record<string, boolean>)[s.value];
    return false;
  });
}

/**
 * The board's places with the missing panels taken out: panels whose rows
 * overlap form a band; each band's empty columns close up and what is left
 * stretches to 24; bands then stack with no gap between them.
 */
export function reflow(places: BoardPlace[]): BoardPlace[] {
  const order = places.map((p, i) => i).sort((a, b) => places[a]!.y - places[b]!.y || places[a]!.x - places[b]!.x);
  const out: BoardPlace[] = places.map((p) => ({ ...p }));
  let top = 0;
  for (let i = 0; i < order.length;) {
    const band = [order[i]!];
    let bottom = places[order[i]!]!.y + places[order[i]!]!.h;
    for (i++; i < order.length && places[order[i]!]!.y < bottom; i++) {
      band.push(order[i]!);
      bottom = Math.max(bottom, places[order[i]!]!.y + places[order[i]!]!.h);
    }
    const y0 = Math.min(...band.map((j) => places[j]!.y));
    const used = new Array<boolean>(COLUMNS).fill(false);
    for (const j of band) for (let c = places[j]!.x; c < Math.min(COLUMNS, places[j]!.x + places[j]!.w); c++) used[c] = true;
    const total = used.filter(Boolean).length || COLUMNS;
    const at = (col: number) => Math.round(used.slice(0, col).filter(Boolean).length * COLUMNS / total);
    for (const j of band) {
      const p = places[j]!;
      const x = at(p.x);
      out[j] = { x, w: Math.max(1, at(Math.min(COLUMNS, p.x + p.w)) - x), y: top + p.y - y0, h: p.h };
    }
    top += bottom - y0;
  }
  return out;
}

/* ---------- panels ---------- */

function sparkline(values: Array<number | null>, c: string): SVGElement {
  const box = svg('svg', { class: 'pz-spark', viewBox: '0 0 100 24', preserveAspectRatio: 'none', 'aria-hidden': 'true' });
  const ys = values.map((v, i) => [i, v] as const).filter((p): p is readonly [number, number] => p[1] != null);
  if (ys.length < 2) return box;
  const lo = Math.min(...ys.map((p) => p[1])), hi = Math.max(...ys.map((p) => p[1])), n = values.length - 1 || 1;
  const pts = ys.map(([i, v]) => `${(i / n * 100).toFixed(1)},${(hi === lo ? 12 : 22 - (v - lo) / (hi - lo) * 20).toFixed(1)}`);
  box.append(svg('polyline', { points: pts.join(' '), fill: 'none', stroke: c, 'stroke-width': 1.5, 'vector-effect': 'non-scaling-stroke' }));
  return box;
}

const stat: PanelRenderer = (p, body, ctx) => {
  const spec = p.spec, series = lines(p);
  if (!series.length) return false;
  body.classList.toggle('pz-multi', series.length > 1);
  series.forEach((s, i) => {
    const v = lastOf(s), hit = mapped(v, spec.mappings), cell = el('div', 'pz-stat');
    const val = el('div', 'pz-value');
    if (hit?.color && spec.colorMode !== 'none') val.append(dot(ctx.color(hit.color)));
    val.append(hit?.value != null ? String(hit.value) : formatValue(v, spec.format));
    // The label shares the value's line so a short panel still has room for the sparkline.
    if (series.length > 1) val.append(el('span', 'pz-sub', s.label));
    cell.append(val);
    if (spec.sparkline && s.values) cell.append(sparkline(s.values, ctx.series(i)));
    body.append(cell);
  });
};

const gauge: PanelRenderer = (p, body, ctx) => {
  const spec = p.spec, f = spec.format ?? {}, band = bandOf(p), zones = spec.zones ?? {};
  // `markers`: the queries (by index) drawn as an arrow on the dial, e.g. the outside reading, not as the value.
  const marked = new Set<number>(spec.markers ?? []);
  const ofQueries = (keep: boolean) => p.queries.flatMap((q, i) => marked.has(i) === keep ? (q?.series ?? []).filter((x) => !x.band) : []);
  const s = ofQueries(false)[0];
  if (!s) return false;
  const min = spec.min ?? 0, max = spec.max ?? (f.unit === 'percent-decimal' ? 1 : 100);
  const frac = (v: number) => Math.min(1, Math.max(0, (v - min) / ((max - min) || 1)));
  const pt = (fr: number, r: number) => [50 - r * Math.cos(Math.PI * fr), 52 - r * Math.sin(Math.PI * fr)] as const;
  const arc = (a: number, b: number, c: string) => {
    const [x0, y0] = pt(a, 40), [x1, y1] = pt(b, 40);
    return svg('path', { d: `M${x0.toFixed(2)} ${y0.toFixed(2)} A40 40 0 0 1 ${x1.toFixed(2)} ${y1.toFixed(2)}`, fill: 'none', stroke: c, 'stroke-width': 7 });
  };
  const zoneColor = (k: string) => ctx.color(zones[k]?.color ?? ({ below: 'info', inside: 'success', above: 'error' } as Record<string, string>)[k]);
  const v = lastOf(s);
  const g = svg('svg', { class: 'pz-gauge', viewBox: '0 0 100 56', role: 'img', 'aria-label': `${p.title || s.label}: ${formatValue(v, f)}` });
  g.append(arc(0, 1, ctx.css('--pz-track')));
  if (band) {
    const a = frac(band[0]), b = frac(band[1]);
    if (a > 0) g.append(arc(0, a, alpha(zoneColor('below'), 0.45)));
    if (b < 1) g.append(arc(b, 1, alpha(zoneColor('above'), 0.45)));
    if (b > a) g.append(arc(a, b, zoneColor('inside')));
  }
  if (v != null) {
    const [x0, y0] = pt(frac(v), 30), [x1, y1] = pt(frac(v), 47);
    g.append(svg('line', { x1: x0, y1: y0, x2: x1, y2: y1, stroke: ctx.css('--pz-ink'), 'stroke-width': 3, 'stroke-linecap': 'round' }));
  }
  const marks = ofQueries(true).map((m) => ({ label: m.label, v: lastOf(m) })).filter((m): m is { label: string; v: number } => m.v != null);
  const arrow = (fr: number) => {
    // A small arrow just outside the scale, pointing in at the reading.
    const t = Math.PI * fr, [tx, ty] = pt(fr, 44.5), [bx, by] = pt(fr, 51), dx = 3 * Math.sin(t), dy = -3 * Math.cos(t);
    return svg('path', { class: 'pz-mark', d: `M${tx.toFixed(2)} ${ty.toFixed(2)}L${(bx + dx).toFixed(2)} ${(by + dy).toFixed(2)}L${(bx - dx).toFixed(2)} ${(by - dy).toFixed(2)}Z`, fill: ctx.css('--pz-muted') });
  };
  for (const m of marks) g.append(arrow(frac(m.v)));
  if (marks.length) g.setAttribute('aria-label', [g.getAttribute('aria-label'), ...marks.map((m) => `${m.label} ${formatValue(m.v, f)}`)].join(', '));
  const zone = v == null || !band ? null : v < band[0] ? 'below' : v > band[1] ? 'above' : 'inside';
  const sub = el('div', 'pz-sub');
  if (zone) sub.append(dot(zoneColor(zone)), zones[zone]?.name ?? ({ below: 'Below', inside: 'In range', above: 'Above' } as Record<string, string>)[zone]!);
  if (band) sub.append(`${zone ? ' · ' : ''}${formatValue(band[0], f)}–${formatValue(band[1], f)}`);
  body.append(g, el('div', 'pz-value', formatValue(v, f)), sub);
  for (const m of marks) {
    const key = el('div', 'pz-sub pz-mark-key');
    const glyph = svg('svg', { viewBox: '0 0 8 8', 'aria-hidden': 'true' });
    glyph.append(svg('path', { d: 'M1 1H7L4 7Z', fill: ctx.css('--pz-muted') }));
    key.append(glyph, `${m.label} ${formatValue(m.v, f)}`);
    body.append(key);
  }
};

const statePanel: PanelRenderer = (p, body, ctx) => {
  const spec = p.spec, now = Date.now() / 1000, series = lines(p);
  if (!series.length) return false;
  const rows = el('tbody');
  for (const s of series) {
    const meaning = spec.seriesStates?.[s.name] ?? spec;
    const v = s.now ? s.now.value : lastOf(s);
    const stale = s.now?.at && spec.staleAfter && now - s.now.at > spec.staleAfter;
    const state = el('td');
    if (v == null) state.append('–');
    else if (meaning.bits) {
      const on = meaning.bits.filter((b: any) => (v >> b.bit) & 1);
      if (!on.length) state.append(dot(ctx.color('success')), 'None');
      on.forEach((b: any, i: number) => state.append(i ? ', ' : '', dot(ctx.color(b.color)), b.label));
    } else {
      const st = (meaning.states ?? []).find((x: any) => (typeof x.value === 'boolean' ? +x.value : x.value) === v);
      if (st) state.append(dot(ctx.color(st.color)), st.label); else state.append(formatValue(v));
    }
    const tr = el('tr', stale ? 'pz-stale' : null);
    tr.append(el('td', null, spec.labels?.[s.name] ?? s.label), state,
      el('td', 'pz-muted pz-num', stale ? 'stale' : s.now?.since ? `for ${ago(now - s.now.since)}` : ''));
    rows.append(tr);
  }
  const t = el('table', 'pz-table');
  t.append(rows);
  body.append(t);
};

const table: PanelRenderer = (p, body, ctx) => {
  const spec = p.spec, series = lines(p);
  if (!series.length) return false;
  const settings: any[] = spec.columnSettings ?? [];
  let cols = settings.filter((c) => ['name', 'value', 'timestamp'].includes(c.name) && !c.hide);
  if (!spec.defaultColumnHidden) cols = cols.concat(['name', 'value'].filter((n) => !settings.some((c) => c.name === n)).map((name) => ({ name })));
  if (!cols.length) return false;
  const head = el('tr');
  cols.forEach((c) => { const th = el('th', c.name === 'value' ? 'pz-num' : null, c.header ?? c.name); if (c.width) th.style.width = `${c.width}px`; head.append(th); });
  const rows = el('tbody');
  for (const s of series) {
    const tr = el('tr');
    for (const c of cols) {
      const raw = c.name === 'name' ? s.label : c.name === 'value' ? lastOf(s) : s.now?.at ?? null;
      const td = el('td', c.name === 'value' ? 'pz-num' : null);
      const hit = cellFor(raw, (c.cellSettings ?? []).concat(spec.cellSettings ?? []));
      if (hit?.textColor) td.append(dot(ctx.color(hit.textColor)));
      const text = c.name === 'timestamp' ? (raw ? new Date((raw as number) * 1000).toLocaleString() : '–')
        : c.name === 'value' ? formatValue(raw, c.format) : String(raw);
      td.append(`${hit?.prefix ?? ''}${hit?.text ?? text}${hit?.suffix ?? ''}`);
      tr.append(td);
    }
    rows.append(tr);
  }
  const t = el('table', 'pz-table'), thead = el('thead');
  thead.append(head);
  t.append(thead, rows);
  body.append(t);
};

const embed: PanelRenderer = (p, body) => {
  let url: URL;
  try { url = new URL(p.spec.url); } catch { return false; }
  if (url.protocol !== 'https:') return false;
  const frame = el('iframe', 'pz-embed');
  frame.src = url.href;
  frame.title = p.title || 'Embedded page';
  frame.loading = 'lazy';
  frame.referrerPolicy = 'no-referrer';
  if (p.spec.allowFullscreen) frame.allow = 'fullscreen';
  body.append(frame);
};

/* On/off series shaded the plot's full height over each bucket they were on in. */
function shadePlugin(shades: Array<{ t: number[]; values: Array<number | null>; fill: string }>) {
  return { hooks: { drawClear: [(u: any) => {
    const { ctx } = u, top = u.bbox.top, h = u.bbox.height, { min, max } = u.scales.x;
    ctx.save();
    for (const { t, values, fill } of shades) {
      ctx.fillStyle = fill;
      const step = t.length > 1 ? t[1]! - t[0]! : 300;
      values.forEach((v, i) => {
        const a = t[i]!, b = i + 1 < t.length ? t[i + 1]! : Math.min(a + step, Date.now() / 1000);
        if (!(v != null && v > 0) || b < min || a > max) return;
        const x0 = u.valToPos(Math.max(a, min), 'x', true), x1 = u.valToPos(Math.min(b, max), 'x', true);
        ctx.fillRect(x0, top, Math.max(x1 - x0, 2), h);
      });
    }
    ctx.restore();
  }] } };
}

/* A query's band (its target range), filled between its edges under the lines. */
function bandPlugin(bands: Array<{ lo: Array<number | null>; hi: Array<number | null>; fill: string }>) {
  return { hooks: { drawClear: [(u: any) => {
    const { ctx } = u, xs: number[] = u.data[0];
    ctx.save();
    ctx.beginPath();
    ctx.rect(u.bbox.left, u.bbox.top, u.bbox.width, u.bbox.height);
    ctx.clip();
    for (const { lo, hi, fill } of bands) {
      const up: Array<[number, number]> = [], down: Array<[number, number]> = [];
      xs.forEach((x, i) => {
        if (lo[i] == null || hi[i] == null) return;
        const px = u.valToPos(x, 'x', true);
        up.push([px, u.valToPos(hi[i], 'y', true)]);
        down.push([px, u.valToPos(lo[i], 'y', true)]);
      });
      if (!up.length) continue;
      ctx.beginPath();
      up.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
      down.reverse().forEach(([x, y]) => ctx.lineTo(x, y));
      ctx.closePath();
      ctx.fillStyle = fill;
      ctx.fill();
    }
    ctx.restore();
  }] } };
}

const timeSeries: PanelRenderer = (p, body, ctx) => {
  const uPlot = ctx.options.uPlot ?? (globalThis as any).uPlot;
  if (!uPlot) return false;
  const spec = p.spec, visual = spec.visual ?? {}, f = spec.yAxis?.format ?? {}, unit = unitOf(f);
  const xs = [...new Set(p.queries.flatMap((q) => q.t))].sort((a, b) => a - b);
  const plotted: Array<{ label: string; color: string; dash?: number[]; step: boolean; data: Array<number | null> }> = [];
  const shades: Array<{ label: string; color: string; fill: string; t: number[]; values: Array<number | null> }> = [];
  const bands: Array<{ lo: Array<number | null>; hi: Array<number | null>; fill: string }> = [];
  p.queries.forEach((q, i) => {
    const set = (spec.querySettings ?? []).find((s: any) => s.queryIndex === i) ?? {};
    const at = new Map(q.t.map((t, j) => [t, j]));
    const col = (vals: Array<number | null>) => xs.map((x) => at.has(x) ? vals[at.get(x)!] ?? null : null);
    const main = q.series.filter((s) => !s.band && s.values);
    const pick = (k: number) => set.colorMode === 'fixed' && set.colorValue && k === 0 ? ctx.color(set.colorValue) : ctx.series(plotted.length + shades.length);
    if (set.display === 'shade') {
      main.forEach((s, k) => { const c = pick(k); shades.push({ label: s.label, color: c, fill: alpha(c, 0.22), t: q.t, values: s.values! }); });
      return;
    }
    main.forEach((s, k) => plotted.push({ label: s.label, color: pick(k), dash: DASHES[set.lineStyle], step: (set.lineInterpolation ?? visual.lineInterpolation) === 'stepAfter', data: col(s.values!) }));
    const lo = q.series.find((s) => s.band === 'lo'), hi = q.series.find((s) => s.band === 'hi');
    if (lo?.values && hi?.values) bands.push({ lo: col(lo.values), hi: col(hi.values), fill: alpha(set.colorValue ? ctx.color(set.colorValue) : ctx.css('--pz-muted'), Math.max(visual.bandOpacity ?? 0.16, 0.14)) });
  });
  if (!plotted.length) return false;
  if (shades.length) {
    const key = el('div', 'pz-key');
    shades.forEach((s) => { const k = el('span'); k.append(dot(alpha(s.color, 0.6)), s.label); key.append(k); });
    body.parentElement?.querySelector('.pz-head')?.append(key);
  }
  const edges = bands.flatMap((b) => b.lo.concat(b.hi)).filter((v): v is number => v != null);
  const value = (_u: unknown, v: number | null) => v == null ? '' : formatValue(v, f);   // the legend says nothing until hovered
  const font = `11px ${ctx.css('--pz-mono') || 'monospace'}`, stroke = ctx.css('--pz-muted'), grid = { stroke: ctx.css('--pz-grid'), width: 1 };
  const step = uPlot.paths?.stepped ? uPlot.paths.stepped({ align: 1 }) : undefined;
  const zone = ctx.options.timeZone;
  const holder = el('div', 'pz-plot');
  body.append(holder);
  const size = () => {
    const legend = holder.querySelector('.u-legend') as HTMLElement | null;
    return { width: Math.max(120, holder.clientWidth), height: Math.max(80, body.clientHeight - (legend?.offsetHeight ?? 24)) };
  };
  const plot = new uPlot({
    ...size(),
    ...(zone ? { tzDate: (ts: number) => uPlot.tzDate(new Date(ts * 1e3), zone) } : {}),
    cursor: { drag: { x: false, y: false } },
    legend: { live: true },
    scales: { x: { time: true }, y: { range: (_u: unknown, lo: number, hi: number) => {
      const a = edges.length ? Math.min(lo, ...edges) : lo, b = edges.length ? Math.max(hi, ...edges) : hi, pad = (b - a) * 0.08 || 1;
      return [a - pad, b + pad];
    } } },
    plugins: [shadePlugin(shades), bandPlugin(bands)],
    axes: [{ stroke, grid, ticks: grid, font }, { stroke, grid, ticks: grid, font, size: 56, values: (_u: unknown, t: number[]) => t.map((v) => `${+v.toFixed(2)}${unit}`) }],
    series: [{}, ...plotted.map((l) => ({
      label: l.label, stroke: l.color, width: visual.lineWidth ?? 1.5, dash: l.dash, spanGaps: true,
      paths: l.step ? step : undefined, points: { show: false }, value,
    }))],
  }, [xs, ...plotted.map((l) => l.data)], holder);
  const fit = () => { if (holder.clientWidth) plot.setSize(size()); };
  requestAnimationFrame(fit);
  const ro = new ResizeObserver(fit);
  ro.observe(body);
  ctx.cleanup(() => { ro.disconnect(); plot.destroy(); });
};

const DRAW: Record<string, PanelRenderer> = {
  PulzrTimeSeriesChart: timeSeries, StatChart: stat, PulzrGaugePanel: gauge,
  PulzrStatePanel: statePanel, Table: table, PulzrEmbedPanel: embed,
};

/** Draw `board` into `container`, replacing what an earlier call drew there. */
export function renderBoard(container: HTMLElement, board: ResolvedBoard, options: RenderOptions = {}): BoardHandle {
  live.get(container)?.destroy();
  const cleanups: Array<() => void> = [];
  const root = el('div', 'pz-board');
  container.replaceChildren(root);
  const css = (name: string) => getComputedStyle(root).getPropertyValue(name).trim();
  const ctx: RenderContext = {
    css,
    color: (c) => !c ? css('--pz-neutral') : TOKENS.includes(c) ? css(`--pz-${c === 'primary' ? 'info' : c}`) : c,
    series: (i) => css(`--pz-series-${(i % 6) + 1}`),
    cleanup: (fn) => cleanups.push(fn),
    options,
  };
  const picked = (p: BoardPanel) => !p.error
    && !(options.skip ?? []).some((s) => s === p.key || s === p.kind)
    && (!options.only || options.only.some((s) => s === p.key || s === p.kind))
    && Boolean(options.renderers?.[p.key] ?? options.renderers?.[p.kind] ?? DRAW[p.kind]);
  if (board.offline) {
    const places = board.panels.filter(picked).map((p) => p.layout);
    renderNotice(container, board.offline, places.length ? places : undefined);
    return { destroy() { live.delete(container); } };
  }
  const drawn: Array<{ panel: BoardPanel; node: HTMLElement }> = [];
  for (const panel of board.panels.filter(picked)) {
    const node = el('section', `pz-panel pz-${panel.kind.replace(/^Pulzr/, '').toLowerCase()}`);
    node.dataset.key = panel.key;
    const head = el('header', 'pz-head');
    if (panel.title) head.append(el('h3', 'pz-title', panel.title));
    const body = el('div', 'pz-body');
    node.append(head, body);
    const l = panel.layout;   // the board's own place until the reflow below
    node.style.cssText = `--x:${l.x + 1};--y:${l.y + 1};--w:${l.w};--h:${l.h};--wn:${l.w <= 8 ? 12 : 24}`;
    root.append(node);   // in the page before drawing, so a chart can measure itself
    const draw = options.renderers?.[panel.key] ?? options.renderers?.[panel.kind] ?? DRAW[panel.kind]!;
    let kept: void | false = false;
    try { kept = draw(panel, body, ctx); } catch (e) { console.warn('pulzr board: panel', panel.key, e); }
    if (kept === false) node.remove(); else drawn.push({ panel, node });
  }
  const places = reflow(drawn.map((d) => d.panel.layout));
  drawn.forEach(({ node }, i) => {
    const p = places[i]!;
    node.style.cssText = `--x:${p.x + 1};--y:${p.y + 1};--w:${p.w};--h:${p.h};--wn:${p.w <= 8 ? 12 : 24}`;
  });
  const handle = { destroy() { cleanups.splice(0).forEach((fn) => fn()); live.delete(container); } };
  live.set(container, handle);
  return handle;
}

const FIRST_PANELS: BoardPlace[] = [{ x: 0, y: 0, w: 24, h: 8 }, { x: 0, y: 8, w: 24, h: 8 }];

function bones(className: string, places: BoardPlace[]): HTMLElement {
  const root = el('div', className);
  for (const p of reflow(places)) {
    const node = el('div', 'pz-panel pz-bone');
    node.setAttribute('aria-hidden', 'true');
    node.style.cssText = `--x:${p.x + 1};--y:${p.y + 1};--w:${p.w};--h:${p.h};--wn:${p.w <= 8 ? 12 : 24}`;
    root.append(node);
  }
  return root;
}

/** Placeholders shaped like a board's first panels while its data loads. */
export function renderSkeleton(container: HTMLElement, places: BoardPlace[] = FIRST_PANELS): void {
  live.get(container)?.destroy();
  const root = bones('pz-board pz-loading', places);
  root.setAttribute('aria-hidden', 'true');
  container.replaceChildren(root);
}

/** A board's outlines, still, under a notice: for a board with no live data
 *  (its devices offline, under maintenance). `renderBoard` draws this for a
 *  board whose `offline` is set. */
export function renderNotice(container: HTMLElement, notice: BoardNotice = {}, places: BoardPlace[] = FIRST_PANELS): void {
  live.get(container)?.destroy();
  const root = bones('pz-board pz-offline', places);
  const card = el('div', 'pz-notice-card');
  card.setAttribute('role', 'status');
  card.append(el('strong', 'pz-notice-title', notice.title ?? 'Offline'));
  if (notice.text) card.append(el('span', 'pz-notice-text', notice.text));
  const over = el('div', 'pz-notice');
  over.append(card);
  root.append(over);
  container.replaceChildren(root);
}
