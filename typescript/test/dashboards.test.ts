import assert from 'node:assert/strict';
import { test } from 'node:test';

import { reflow } from '../src/board.js';
import { PulzrClient } from '../src/index.js';
import { KEY, json, mockFetch } from './helpers.js';

const EUI = '0280e1fffe9c0f3f';
const SPEC = {
  display: { name: 'Live view' }, duration: '24h',
  panels: {
    temp: { spec: { display: { name: 'Temperature' }, plugin: { kind: 'PulzrTimeSeriesChart', spec: {} },
      queries: [{ spec: { plugin: { kind: 'PulzrFieldQuery', spec: { fields: ['leaf.t'], devices: '$device', names: { 'leaf.t': 'Leaf' }, scale: 1.8, offset: 32 } } } }] } },
    mode: { spec: { display: { name: 'Mode' }, plugin: { kind: 'StatChart', spec: {} },
      queries: [{ spec: { plugin: { kind: 'PulzrFieldQuery', spec: { fields: ['sys.mode'] } } } }] } },
  },
  layouts: [{ spec: { items: [
    { x: 0, y: 3, width: 24, height: 9, content: { $ref: '#/spec/panels/temp' } },
    { x: 0, y: 0, width: 6, height: 3, content: { $ref: '#/spec/panels/mode' } },
  ] } }],
};

test('deviceBoard finds the type board, binds the device and keeps queries out of the result', async () => {
  const fetch = mockFetch((call) => {
    if (call.url.pathname.startsWith('/api/v1/data/devices/')) return json({ ip: { deviceTypeId: 'dt1' } });
    if (call.url.pathname.endsWith('/dashboards')) return json({ result: [{ name: 'week', spec: {} }, { name: 'live', spec: SPEC }] });
    const q = (call.body as any).query;
    assert.deepEqual(q.devices, [EUI]);
    assert.equal(q.names, undefined);
    return q.fields[0] === 'leaf.t'
      ? json({ keys: ['leaf.t'], series: [{ t: '2026-12-13T00:00:00Z', 'leaf.t': 20 }] })
      : json({ keys: ['sys.mode'], series: [], latest: { 'sys.mode': { value: 1, time: '2026-12-13T00:05:00Z' } } });
  });
  const board = await new PulzrClient({ apiKey: KEY, fetch }).dashboards.deviceBoard(EUI, 'live');
  assert.deepEqual(board.panels.map((p) => p.key), ['mode', 'temp']);
  assert.deepEqual(board.panels[1]!.queries[0]!.series[0], { name: 'leaf.t', label: 'Leaf', values: [68] });
  assert.equal(board.panels[0]!.queries[0]!.series[0]!.now!.value, 1);
  assert.ok(!JSON.stringify(board).includes(EUI));
});

test('reflow closes a missing panel up: the rest of its rows widen, rows stack', () => {
  // the shed's live view without its camera (x0 w14 h12)
  const out = reflow([
    { x: 14, y: 0, w: 5, h: 6 }, { x: 19, y: 0, w: 5, h: 6 },
    { x: 14, y: 6, w: 10, h: 3 }, { x: 14, y: 9, w: 10, h: 3 },
    { x: 0, y: 12, w: 24, h: 3 },
  ]);
  assert.deepEqual(out, [
    { x: 0, y: 0, w: 12, h: 6 }, { x: 12, y: 0, w: 12, h: 6 },
    { x: 0, y: 6, w: 24, h: 3 }, { x: 0, y: 9, w: 24, h: 3 },
    { x: 0, y: 12, w: 24, h: 3 },
  ]);
  // a gap above closes, side-by-side panels keep their split
  assert.deepEqual(reflow([{ x: 0, y: 5, w: 12, h: 4 }, { x: 12, y: 5, w: 12, h: 4 }]), [{ x: 0, y: 0, w: 12, h: 4 }, { x: 12, y: 0, w: 12, h: 4 }]);
});
