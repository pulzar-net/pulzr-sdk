/**
 * Verifying a webhook delivery.
 *
 * Deliveries are signed to the Standard Webhooks spec (standardwebhooks.com):
 * `webhook-id` (the event id, the same on every retry), `webhook-timestamp`
 * (unix seconds) and `webhook-signature: v1,<base64>`, an HMAC-SHA256 of
 * `<id>.<timestamp>.<raw body>` made here by that spec's own library,
 * `standardwebhooks`. Two signatures, space-separated, appear for a day after
 * the secret is rotated; either matching is enough.
 *
 * Until 30 June 2027 every delivery also carries the older
 * `Pulzr-Signature: t=<unix seconds>,v1=<hex>[,v1=<hex>]`, and a delivery
 * with only that header is verified with it. The next major version drops it.
 *
 * Tested against vectors shared/events.py produced (sdk/fixtures), so this
 * and the server cannot drift apart without a test failing.
 */

import { Webhook } from 'standardwebhooks';

import { WebhookSignatureError } from './errors.js';
import type { WebhookEvent } from './events.js';

export const WEBHOOK_ID_HEADER = 'webhook-id';
export const WEBHOOK_TIMESTAMP_HEADER = 'webhook-timestamp';
export const WEBHOOK_SIGNATURE_HEADER = 'webhook-signature';
/** @deprecated Sent until 2027-06-30; verify the Standard Webhooks headers. */
export const SIGNATURE_HEADER = 'Pulzr-Signature';
export const EVENT_ID_HEADER = 'Pulzr-Event-Id';
export const EVENT_TYPE_HEADER = 'Pulzr-Event-Type';
export const TOLERANCE_SECONDS = 300;

export type RawBody = string | Uint8Array | ArrayBuffer;

/**
 * The request's headers: a fetch `Headers`, or an object of them in any case
 * (Node's `req.headers`, Express, a plain record). A string is the
 * `Pulzr-Signature` value alone, as this took before.
 */
export type WebhookHeaders =
  | { get(name: string): string | null }
  | Record<string, string | readonly string[] | undefined>
  | string;

export interface VerifyOptions {
  /** Seconds a signature's timestamp may be from `now`. Default 300. */
  tolerance?: number;
  /** Unix seconds; default the current time. */
  now?: number;
}

const encoder = new TextEncoder();

function bytesOf(body: RawBody): Uint8Array {
  if (typeof body === 'string') return encoder.encode(body);
  if (body instanceof Uint8Array) return body;
  return new Uint8Array(body);
}

function headerReader(headers: WebhookHeaders | null | undefined): (name: string) => string | undefined {
  if (headers == null) return () => undefined;
  if (typeof headers === 'string') {
    const value = headers;
    return (name) => (name === SIGNATURE_HEADER.toLowerCase() ? value : undefined);
  }
  if (typeof (headers as { get?: unknown }).get === 'function') {
    const h = headers as { get(name: string): string | null };
    return (name) => h.get(name) ?? undefined;
  }
  const named = new Map<string, string>();
  for (const [k, v] of Object.entries(headers as Record<string, string | readonly string[] | undefined>)) {
    if (v !== undefined) named.set(k.toLowerCase(), typeof v === 'string' ? v : v.join(', '));
  }
  return (name) => named.get(name);
}

/**
 * The verified body must be the bytes as received. A body parsed and
 * re-serialized -- `JSON.stringify(req.body)` -- differs in whitespace or key
 * order often enough that it will fail here, correctly.
 *
 * A delivery with any Standard Webhooks header is judged by those alone, so
 * stripping them cannot fall back to the older scheme; one with only
 * `Pulzr-Signature` is judged by that, until the next major version.
 */
export async function verifyWebhook(
  secret: string | readonly string[],
  rawBody: RawBody,
  headers: WebhookHeaders | null | undefined,
  opts: VerifyOptions = {},
): Promise<boolean> {
  const read = headerReader(headers);
  const secrets = typeof secret === 'string' ? [secret] : [...secret];
  const now = opts.now ?? Date.now() / 1000;
  const tolerance = opts.tolerance ?? TOLERANCE_SECONDS;
  const id = read(WEBHOOK_ID_HEADER);
  const timestamp = read(WEBHOOK_TIMESTAMP_HEADER);
  const signatures = read(WEBHOOK_SIGNATURE_HEADER);
  if (id !== undefined || timestamp !== undefined || signatures !== undefined) {
    return verifyStandard(secrets, bytesOf(rawBody), id, timestamp, signatures, now, tolerance);
  }
  const legacy = read(SIGNATURE_HEADER.toLowerCase());
  if (!legacy) return false;
  return verifyLegacy(secrets, bytesOf(rawBody), legacy, now, tolerance);
}

/** The event in a delivery, once its signature is verified. Throws WebhookSignatureError. */
export async function constructEvent(
  secret: string | readonly string[],
  rawBody: RawBody,
  headers: WebhookHeaders | null | undefined,
  opts: VerifyOptions = {},
): Promise<WebhookEvent> {
  if (!headers) throw new WebhookSignatureError('No webhook signature headers');
  if (!(await verifyWebhook(secret, rawBody, headers, opts))) {
    throw new WebhookSignatureError('The webhook signature did not verify');
  }
  const text = typeof rawBody === 'string' ? rawBody : new TextDecoder().decode(bytesOf(rawBody));
  try {
    return JSON.parse(text) as WebhookEvent;
  } catch (cause) {
    throw new WebhookSignatureError('The webhook body is not JSON', { cause });
  }
}

/**
 * The library's own verify reads the wall clock with a fixed five minutes;
 * `now` and `tolerance` are this function's to honour, so the window is
 * checked here and the library makes the signature to compare.
 */
function verifyStandard(
  secrets: string[],
  body: Uint8Array,
  id: string | undefined,
  timestamp: string | undefined,
  signatures: string | undefined,
  now: number,
  tolerance: number,
): boolean {
  if (!id || !timestamp || !signatures || !/^[0-9]+$/.test(timestamp)) return false;
  const seconds = Number(timestamp);
  if (Math.abs(now - seconds) > tolerance) return false;
  const at = new Date(seconds * 1000);
  const offered = signatures.split(' ');
  let matched = false;
  for (const s of secrets) {
    let expected: string;
    try {
      expected = new Webhook(s).sign(id, at, body);
    } catch {
      continue; // not base64 after `whsec_`: matches nothing
    }
    // Every candidate is compared, without stopping at the first match, so
    // the time taken says nothing about which one matched.
    for (const candidate of offered) if (timingSafeEqual(expected, candidate)) matched = true;
  }
  return matched;
}

async function verifyLegacy(
  secrets: string[],
  body: Uint8Array,
  header: string,
  now: number,
  tolerance: number,
): Promise<boolean> {
  const parsed = parseLegacyHeader(header);
  if (!parsed) return false;
  if (Math.abs(now - Number(parsed.timestamp)) > tolerance) return false;
  if (parsed.signatures.length === 0) return false;

  const prefix = encoder.encode(`${parsed.timestamp}.`);
  const message = new Uint8Array(prefix.length + body.length);
  message.set(prefix, 0);
  message.set(body, prefix.length);

  const subtle = await subtleCrypto();
  let matched = false;
  for (const s of secrets) {
    const key = await subtle.importKey('raw', encoder.encode(s), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
    const expected = hex(new Uint8Array(await subtle.sign('HMAC', key, message)));
    for (const candidate of parsed.signatures) if (timingSafeEqual(expected, candidate)) matched = true;
  }
  return matched;
}

/**
 * `t` and every `v1`, or null where events.verify would return False: a part
 * without `=`, no `t`, or a `t` that Python's int() refuses. The timestamp is
 * returned as int() would print it, because that is what was signed.
 */
function parseLegacyHeader(header: string): { timestamp: string; signatures: string[] } | null {
  const pairs: Array<[string, string]> = [];
  for (const part of header.split(',')) {
    const at = part.indexOf('=');
    if (at === -1) return null;
    pairs.push([part.slice(0, at), part.slice(at + 1)]);
  }
  // dict() keeps the last of a repeated key.
  const t = pairs.filter(([k]) => k === 't').pop()?.[1];
  if (t === undefined) return null;
  const trimmed = t.trim();
  if (!/^[+-]?\d+(_\d+)*$/.test(trimmed)) return null;
  const timestamp = BigInt(trimmed.replace(/_/g, '')).toString();
  return { timestamp, signatures: pairs.filter(([k]) => k === 'v1').map(([, v]) => v) };
}

function hex(bytes: Uint8Array): string {
  let out = '';
  for (const b of bytes) out += b.toString(16).padStart(2, '0');
  return out;
}

function timingSafeEqual(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

// Node 18 has WebCrypto but does not put it on globalThis without a flag.
// The specifier is a variable so a browser bundler does not try to resolve it.
// Only the imported one is cached: the global is cheap to read, and reading it
// each time keeps a test that hides it honest.
let imported: SubtleCrypto | undefined;
async function subtleCrypto(): Promise<SubtleCrypto> {
  const global = (globalThis as { crypto?: Crypto }).crypto;
  if (global?.subtle) return global.subtle;
  if (imported) return imported;
  const specifier = 'node:crypto';
  const mod = (await import(specifier)) as { webcrypto?: { subtle?: SubtleCrypto } };
  if (!mod.webcrypto?.subtle) throw new Error('No WebCrypto available to verify webhook signatures');
  return (imported = mod.webcrypto.subtle);
}
