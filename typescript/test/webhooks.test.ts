import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';

import { Webhook } from 'standardwebhooks';

import {
  SIGNATURE_HEADER,
  WEBHOOK_ID_HEADER,
  WEBHOOK_SIGNATURE_HEADER,
  WEBHOOK_TIMESTAMP_HEADER,
  WebhookSignatureError,
  constructEvent,
  verifyWebhook,
} from '../src/index.js';

interface Case {
  name: string;
  note: string;
  secret: string;
  body: string;
  bodyBase64: string;
  headers: Record<string, string>;
  now: number;
  tolerance: number;
  valid: boolean;
}

// dist-test/test/ -> sdk/fixtures/
const fixtures = JSON.parse(
  readFileSync(new URL('../../../fixtures/webhook-signatures.json', import.meta.url), 'utf8'),
) as { headers: Record<string, string>; cases: Case[] };

const bytes = (c: Case) => new Uint8Array(Buffer.from(c.bodyBase64, 'base64'));
const named = (name: string) => fixtures.cases.find((c) => c.name === name)!;

test('the fixtures name the headers the SDK reads', () => {
  assert.deepEqual(fixtures.headers, {
    id: WEBHOOK_ID_HEADER,
    timestamp: WEBHOOK_TIMESTAMP_HEADER,
    signature: WEBHOOK_SIGNATURE_HEADER,
    legacy: SIGNATURE_HEADER,
  });
  assert.ok(fixtures.cases.length >= 24);
});

for (const c of fixtures.cases) {
  test(`fixture ${c.name}: ${c.note}`, async () => {
    const opts = { now: c.now, tolerance: c.tolerance };
    assert.equal(await verifyWebhook(c.secret, bytes(c), c.headers, opts), c.valid, 'Uint8Array');
    // The same bytes, as an ArrayBuffer and as the decoded string.
    const view = bytes(c);
    const buffer = view.buffer.slice(view.byteOffset, view.byteOffset + view.byteLength) as ArrayBuffer;
    assert.equal(await verifyWebhook(c.secret, buffer, c.headers, opts), c.valid, 'ArrayBuffer');
    assert.equal(await verifyWebhook(c.secret, c.body, c.headers, opts), c.valid, 'string');
    // A fetch Headers, as a Worker or Next.js route hands it over.
    assert.equal(await verifyWebhook(c.secret, bytes(c), new Headers(c.headers), opts), c.valid, 'Headers');
    // A list holding the secret and a stranger verifies exactly as the secret alone.
    assert.equal(await verifyWebhook(['whsec_' + '00'.repeat(24), c.secret], bytes(c), c.headers, opts), c.valid, 'list');
  });
}

const valid = named('valid');
const expired = named('expired');
const legacy = named('legacy-valid');

test('the old call, with the Pulzr-Signature value, still verifies', async () => {
  const header = legacy.headers[SIGNATURE_HEADER]!;
  assert.equal(await verifyWebhook(legacy.secret, bytes(legacy), header, { now: legacy.now }), true);
  assert.equal(await verifyWebhook(legacy.secret, bytes(legacy), header, { now: legacy.now + 301 }), false);
});

test('the spec library made the same signature', () => {
  const c = named('both-schemes');
  const at = new Date(Number(c.headers[WEBHOOK_TIMESTAMP_HEADER]) * 1000);
  assert.equal(new Webhook(c.secret).sign(c.headers[WEBHOOK_ID_HEADER]!, at, bytes(c)), c.headers[WEBHOOK_SIGNATURE_HEADER]);
});

test('an empty secret list verifies nothing', async () => {
  assert.equal(await verifyWebhook([], bytes(valid), valid.headers, { now: valid.now }), false);
});

test('the default tolerance is 300 s', async () => {
  assert.equal(await verifyWebhook(expired.secret, bytes(expired), expired.headers, { now: expired.now }), false);
  assert.equal(await verifyWebhook(expired.secret, bytes(expired), expired.headers, { now: expired.now - 1 }), true);
});

test('a wider tolerance accepts an older delivery', async () => {
  assert.equal(
    await verifyWebhook(expired.secret, bytes(expired), expired.headers, { now: expired.now, tolerance: 400 }),
    true,
  );
});

test('constructEvent returns the typed envelope', async () => {
  const event = await constructEvent(valid.secret, bytes(valid), valid.headers, { now: valid.now });
  assert.equal(event.id, 'evt_01K7ZQ8V3N4M2X9B6C5D7E8F0G');
  assert.equal(event.type, 'uplink.received');
  if (event.type === 'uplink.received') assert.equal(event.data.device.name, 'Lot B 14');
});

test('constructEvent throws WebhookSignatureError on a bad or missing signature', async () => {
  await assert.rejects(constructEvent(valid.secret, bytes(valid), valid.headers, { now: valid.now + 1000 }),
    WebhookSignatureError);
  await assert.rejects(constructEvent(valid.secret, bytes(valid), undefined), WebhookSignatureError);
  await assert.rejects(constructEvent(valid.secret, bytes(valid), {}), WebhookSignatureError);
  await assert.rejects(constructEvent('whsec_other', valid.body, valid.headers, { now: valid.now }),
    WebhookSignatureError);
});

test('garbage is false, not an exception', async () => {
  for (const headers of ['', 't=', 'v1=ab,t=1', 't=1,v1=é', ',,,',
    { 'webhook-id': 'x', 'webhook-timestamp': '1', 'webhook-signature': 'v1,é' },
    { 'webhook-id': 'x', 'webhook-timestamp': '1e3', 'webhook-signature': 'v1,a' },
    { 'webhook-id': 'x', 'webhook-timestamp': '1', 'webhook-signature': '' }]) {
    assert.equal(await verifyWebhook('whsec_x', '{}', headers, { now: 1 }), false, JSON.stringify(headers));
  }
});

test('verifies without a global crypto, as on Node 18', async () => {
  const descriptor = Object.getOwnPropertyDescriptor(globalThis, 'crypto');
  Object.defineProperty(globalThis, 'crypto', { value: undefined, configurable: true, writable: true });
  try {
    assert.equal((globalThis as { crypto?: unknown }).crypto, undefined);
    for (const c of [valid, legacy]) {
      assert.equal(await verifyWebhook(c.secret, bytes(c), c.headers, { now: c.now }), true, c.name);
      assert.equal(await verifyWebhook(c.secret, bytes(c), c.headers, { now: c.now + 1000 }), false, c.name);
    }
  } finally {
    if (descriptor) Object.defineProperty(globalThis, 'crypto', descriptor);
    else delete (globalThis as { crypto?: unknown }).crypto;
  }
  // Put back as it was: present on Node 19+, absent on Node 18, where there
  // was nothing to restore and asserting one existed failed every run.
  assert.equal(Object.getOwnPropertyDescriptor(globalThis, 'crypto')?.value,
               descriptor?.value);
});
