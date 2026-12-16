import assert from 'node:assert/strict';
import { test } from 'node:test';
import { renderBoard } from '../src/board.js';

// Just enough DOM for the renderer's offline path.
class Node {
  className = ''; textContent = ''; children: Node[] = []; attrs: Record<string, string> = {};
  style = { cssText: '' }; dataset: Record<string, string> = {};
  constructor(public tag: string) {}
  append(...n: Array<Node | string>) { for (const c of n) { if (typeof c === 'string') { const t = new Node('#text'); t.textContent = c; this.children.push(t); } else this.children.push(c); } }
  getAttribute(k: string) { return this.attrs[k] ?? null; }
  get text(): string { return this.textContent + this.children.map((c) => c.text).join(''); }
  replaceChildren(...n: Node[]) { this.children = n; }
  setAttribute(k: string, v: string) { this.attrs[k] = v; }
  all(): Node[] { return [this, ...this.children.flatMap((c) => c.all())]; }
}
(globalThis as any).document = { createElement: (tag: string) => new Node(tag), createElementNS: (_: string, tag: string) => new Node(tag) };
(globalThis as any).getComputedStyle = () => ({ getPropertyValue: () => '#888' });

const panel = (key: string, kind: string) => ({
  key, kind, title: key, layout: { x: 0, y: 0, w: 12, h: 6 }, spec: {},
  queries: [{ series: [{ name: 'cham.t', label: 'Chamber', values: [99] }] }],
});

test('an offline board draws outlines of the panels it would show under the notice, and no data', () => {
  const box = new Node('div');
  renderBoard(box as any, {
    title: null, duration: '24h', offline: { title: 'System maintenance', text: 'Back soon.' },
    panels: [panel('temp', 'PulzrTimeSeriesChart'), panel('rh', 'PulzrTimeSeriesChart'), panel('gauge', 'PulzrGaugePanel')],
  } as any, { only: ['PulzrTimeSeriesChart'] });
  const nodes = box.all();
  assert.equal(nodes.filter((n) => n.className.includes('pz-bone')).length, 2);
  const card = nodes.find((n) => n.className === 'pz-notice-card')!;
  assert.equal(card.attrs.role, 'status');
  assert.deepEqual(card.children.map((n) => n.textContent), ['System maintenance', 'Back soon.']);
  assert.ok(!nodes.some((n) => n.textContent.includes('99')));
});

test('a gauge draws its markers queries as arrows with a key, and its value from the rest', () => {
  const box = new Node('div');
  const q = (name: string, label: string, v: number) => ({ series: [{ name, label, values: [v], now: { value: v } }] });
  renderBoard(box as any, {
    title: null, duration: '24h',
    panels: [{ key: 'chamberT', kind: 'PulzrGaugePanel', title: 'Chamber temperature', layout: { x: 0, y: 0, w: 12, h: 6 },
      spec: { min: 50, max: 140, format: { unit: 'fahrenheit', decimalPlaces: 1 }, markers: [1] },
      queries: [q('cham.t', 'Chamber', 69.8), q('ext.t', 'Outside', 42.1)] }],
  } as any);
  const nodes = box.all();
  assert.equal(nodes.find((n) => n.className === 'pz-value')!.text, '69.8°F');
  assert.equal(nodes.filter((n) => n.attrs.class === 'pz-mark').length, 1);
  assert.equal(nodes.find((n) => n.className.includes('pz-mark-key'))!.text, 'Outside 42.1°F');
  assert.match(nodes.find((n) => n.attrs.class === 'pz-gauge')!.attrs['aria-label']!, /Outside 42\.1°F/);
});
