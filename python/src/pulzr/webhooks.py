"""Verifying a webhook delivery.

Deliveries are signed to the Standard Webhooks spec (standardwebhooks.com):

    webhook-id: evt_01J9...              the event id, the same on every retry
    webhook-timestamp: 1792000000        unix seconds, when this attempt was signed
    webhook-signature: v1,<base64>       HMAC-SHA256 of "<id>.<timestamp>.<body>"

and the signature is made here by that spec's own library, `standardwebhooks`.
For a day after a secret is rotated there are two signatures, space-separated;
either matching is enough.

Until 30 June 2027 every delivery also carries the older
`Pulzr-Signature: t=<unix>,v1=<hex>`, and a delivery that has only that header
is verified with it. The next major version drops it.

Mirrors `verify` in the server's shared/events.py and is tested against vectors
that code generated (sdk/fixtures/webhook-signatures.json), so the two cannot
drift apart unseen.

Verify the raw request bytes, before any JSON parsing: re-serialising the
parsed body changes its bytes and the MAC with them.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import re
import time
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List, Mapping, Optional, Union

from standardwebhooks import Webhook

from .errors import SignatureVerificationError

WEBHOOK_ID_HEADER = 'webhook-id'
WEBHOOK_TIMESTAMP_HEADER = 'webhook-timestamp'
WEBHOOK_SIGNATURE_HEADER = 'webhook-signature'
# Deprecated: sent until 2027-06-30, read by the fallback until the next major.
SIGNATURE_HEADER = 'Pulzr-Signature'
EVENT_ID_HEADER = 'Pulzr-Event-Id'
EVENT_TYPE_HEADER = 'Pulzr-Event-Type'
TOLERANCE_SECONDS = 300

Secret = Union[str, Iterable[str]]
Body = Union[bytes, bytearray, memoryview, str]
# The request's headers as the framework hands them over (Flask, Django,
# Starlette, http.server, a dict): names in any case. A str is the
# `Pulzr-Signature` value alone, as this took before.
Headers = Union[Mapping[str, str], str, None]


def _secrets(secret: Secret) -> List[str]:
    return [secret] if isinstance(secret, str) else list(secret)


def _bytes(body: Body) -> bytes:
    return body.encode('utf-8') if isinstance(body, str) else bytes(body)


def _named(headers: Headers) -> Dict[str, str]:
    if not headers:
        return {}
    if isinstance(headers, str):
        return {SIGNATURE_HEADER.lower(): headers}
    return {str(k).lower(): v for k, v in headers.items()}


def _verify_standard(secrets: List[str], body: bytes, msg_id: Optional[str],
                     timestamp: Optional[str], signatures: Optional[str],
                     tolerance: float, now: float) -> bool:
    # The library's own verify reads the wall clock with a fixed five
    # minutes; `tolerance` and `now` are this function's to honour, so the
    # window is checked here and the library makes the signature to compare.
    if not (msg_id and timestamp and signatures) or not re.fullmatch(r'[0-9]+', timestamp):
        return False
    if abs(now - int(timestamp)) > tolerance:
        return False
    at = datetime.fromtimestamp(int(timestamp), timezone.utc)
    offered = [s.encode() for s in signatures.split(' ')]
    matched = False
    for secret in secrets:
        try:
            expected = Webhook(secret).sign(msg_id, at, body).encode()
        except ValueError:      # not base64 after `whsec_`: matches nothing
            continue
        # Every one compared, so the time taken says nothing about which.
        for candidate in offered:
            matched |= hmac.compare_digest(expected, candidate)
    return matched


def _legacy_mac(secret: str, timestamp: int, body: bytes) -> str:
    return hmac.new(secret.encode(), f'{timestamp}.'.encode() + body, hashlib.sha256).hexdigest()


def _verify_legacy(secrets: List[str], body: bytes, header: str,
                   tolerance: float, now: float) -> bool:
    try:
        pairs = [p.split('=', 1) for p in header.split(',')]
        timestamp = int(dict(pairs)['t'])
    except (ValueError, KeyError):
        return False
    if abs(now - timestamp) > tolerance:
        return False
    candidates = [v.encode() for k, v in pairs if k == 'v1']
    # Comparing bytes, not str: compare_digest refuses non-ASCII text, and a
    # mangled header should be a False, not a TypeError in the receiver.
    return any(hmac.compare_digest(_legacy_mac(s, timestamp, body).encode(), c)
               for s in secrets for c in candidates)


def verify_signature(secret: Secret, body: Body, headers: Headers,
                     tolerance: float = TOLERANCE_SECONDS, now: Optional[float] = None) -> bool:
    """Whether the delivery's `headers` are a valid signature of `body`.

    `secret` is the `whsec_...` string as the console showed it, or a list:
    during a rotation a receiver can hold the new and the old secret and
    accept either.

    A delivery with any Standard Webhooks header is judged by those alone, so
    stripping them cannot fall back to the older scheme; one with only
    `Pulzr-Signature` is judged by that, until the next major version.
    """
    named = _named(headers)
    secrets = _secrets(secret)
    payload = _bytes(body)
    now = time.time() if now is None else now
    standard = [named.get(h) for h in (WEBHOOK_ID_HEADER, WEBHOOK_TIMESTAMP_HEADER,
                                       WEBHOOK_SIGNATURE_HEADER)]
    if any(v is not None for v in standard):
        return _verify_standard(secrets, payload, *standard, tolerance, now)
    legacy = named.get(SIGNATURE_HEADER.lower())
    return bool(legacy) and _verify_legacy(secrets, payload, legacy, tolerance, now)


def construct_event(secret: Secret, body: Body, headers: Headers,
                    tolerance: float = TOLERANCE_SECONDS,
                    now: Optional[float] = None) -> Dict[str, Any]:
    """The verified event envelope, or SignatureVerificationError."""
    if not verify_signature(secret, body, headers, tolerance=tolerance, now=now):
        raise SignatureVerificationError('The webhook signature does not match this body')
    return json.loads(_bytes(body))


def signed_headers(secret: Secret, body: Body, event_id: str,
                   timestamp: Optional[int] = None) -> Dict[str, str]:
    """The signature headers Pulzr sends with `body`, for testing a receiver:
    the Standard Webhooks three and, until it is retired, `Pulzr-Signature`.
    Production deliveries are signed by Pulzr."""
    timestamp = int(timestamp if timestamp is not None else time.time())
    secrets = _secrets(secret)
    payload = _bytes(body)
    at = datetime.fromtimestamp(timestamp, timezone.utc)
    return {
        WEBHOOK_ID_HEADER: event_id,
        WEBHOOK_TIMESTAMP_HEADER: str(timestamp),
        WEBHOOK_SIGNATURE_HEADER: ' '.join(Webhook(s).sign(event_id, at, payload) for s in secrets),
        SIGNATURE_HEADER: sign(secrets, payload, timestamp),
    }


def sign(secret: Secret, body: Body, timestamp: Optional[int] = None) -> str:
    """Deprecated: the `Pulzr-Signature` value alone. Use `signed_headers`."""
    timestamp = int(timestamp if timestamp is not None else time.time())
    payload = _bytes(body)
    return f't={timestamp},' + ','.join(f'v1={_legacy_mac(s, timestamp, payload)}'
                                         for s in _secrets(secret))


__all__ = ['verify_signature', 'construct_event', 'signed_headers', 'sign',
           'SignatureVerificationError', 'WEBHOOK_ID_HEADER', 'WEBHOOK_TIMESTAMP_HEADER',
           'WEBHOOK_SIGNATURE_HEADER', 'SIGNATURE_HEADER', 'EVENT_ID_HEADER', 'EVENT_TYPE_HEADER',
           'TOLERANCE_SECONDS']
