#!/usr/bin/env python3
"""Webhook signature vectors for both SDKs, made by the code that signs.

The SDKs verify deliveries in two languages. A test each SDK wrote against
its own idea of the format would pass while all three disagreed, so the
vectors come from `events.sign` and the expected answer from `events.verify`:
the server is the reference and the SDKs are tested against what it actually
sends -- the Standard Webhooks headers, and the older `Pulzr-Signature` alone
for the fallback the SDKs keep until it is retired.

Deterministic -- fixed secrets and timestamps -- so `--check` can tell a stale
file from a current one.

    python sdk/fixtures/generate.py          # rewrite webhook-signatures.json
    python sdk/fixtures/generate.py --check  # exit 1 if it is out of date

Needs `standardwebhooks` (pinned in event-dispatch/requirements.txt).
"""

import base64
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'shared'))

import events  # noqa: E402

OUT = os.path.join(HERE, 'webhook-signatures.json')

T = 1792000000
ID = 'evt_01K7ZQ8V3N4M2X9B6C5D7E8F0G'
# Secrets as they were made before the move (hex after the prefix), and one
# as they are made now (base64), which both schemes take as they are.
NEW = 'whsec_' + '1f' * 24
OLD = 'whsec_' + 'a0' * 24
OTHER = 'whsec_' + '77' * 24
BASE64 = 'whsec_' + base64.b64encode(bytes(range(32))).decode()

BODY = json.dumps(events.envelope(
    ID, 'uplink.received', '2026-10-13T14:02:11.402Z',
    'usc', 'a84041000181c061',
    # The shape event-dispatch emits, so the vectors double as an example.
    {'device': {'devEui': 'a84041000181c061', 'name': 'Lot B 14',
                'applicationId': '5b3c1e9a-2f4d-4c8e-9a71-0d2b6c8e4f10',
                'deviceTypeId': '9e0f6a52-7c1b-4d3e-8f2a-6b5c4d3e2f1a'},
     'readings': [{'quantity': 'temperature', 'channel': None, 'value': 21.4,
                   'unit': '°C', 'field': 'TempC_SHT'},
                  {'quantity': 'occupancy', 'channel': None, 'value': True,
                   'unit': None, 'field': 'occupied'}],
     'fields': {'TempC_SHT': 21.4, 'occupied': True},
     'radio': {'rssi': -97, 'snr': 7.5, 'gatewayId': '0016c001f1500a5b', 'gatewayCount': 2},
     'fPort': 2, 'seq': 1442, 'time': '2026-10-13T14:02:11.120Z'},
), separators=(',', ':')).encode()

UNICODE = json.dumps({'id': 'evt_x', 'data': {'name': 'Bâtiment Zürich — 東'}},
                     ensure_ascii=False, separators=(',', ':')).encode()


def case(name, body, headers, secret, now, note):
    return {
        'name': name,
        'note': note,
        'secret': secret,
        'body': body.decode(),
        'bodyBase64': base64.b64encode(body).decode(),
        'headers': headers,
        'now': now,
        'tolerance': events.TOLERANCE_SECONDS,
        'valid': events.verify(secret, body, headers, now=now),
    }


def standard(signed):
    return {k: v for k, v in signed.items() if k != events.LEGACY_SIGNATURE_HEADER}


def legacy(signed):
    return {events.LEGACY_SIGNATURE_HEADER: signed[events.LEGACY_SIGNATURE_HEADER]}


def vectors():
    signed = events.sign(NEW, ID, BODY, T)
    rotated = events.sign([NEW, OLD], ID, BODY, T)
    one = standard(signed)
    sig = events.WEBHOOK_SIGNATURE_HEADER
    out = [
        case('valid', BODY, one, NEW, T + 5, 'one v1, inside tolerance'),
        case('valid-at-tolerance', BODY, one, NEW, T + 300, 'exactly 300 s old is accepted'),
        case('expired', BODY, one, NEW, T + 301, 'one second past tolerance'),
        case('from-the-future', BODY, one, NEW, T - 301, 'timestamp ahead of the receiver by more than tolerance'),
        case('rotation-new-secret', BODY, standard(rotated), NEW, T, 'two v1 during a rotation; receiver has the new secret'),
        case('rotation-old-secret', BODY, standard(rotated), OLD, T, 'two v1 during a rotation; receiver still has the old secret'),
        case('wrong-secret', BODY, one, OTHER, T, 'signed with a different secret'),
        case('tampered-body', BODY.replace(b'21.4', b'31.4'), one, NEW, T, 'one byte of the body changed after signing'),
        case('tampered-id', BODY, {**one, events.WEBHOOK_ID_HEADER: 'evt_other'}, NEW, T, 'the id is signed too'),
        case('unicode-body', UNICODE, standard(events.sign(NEW, ID, UNICODE, T)), NEW, T, 'non-ASCII body; the MAC is over the UTF-8 bytes'),
        case('base64-secret', BODY, standard(events.sign(BASE64, ID, BODY, T)), BASE64, T, 'a secret made after the move, base64 after the prefix'),
        case('unknown-version-ignored', BODY, {**one, sig: 'v1a,ZGVhZGJlZWY= ' + one[sig]}, NEW, T, 'a signature version the receiver does not know is skipped'),
        case('header-names-any-case', BODY, {k.title(): v for k, v in one.items()}, NEW, T, 'HTTP header names are case-insensitive'),
        case('no-signature', BODY, {k: v for k, v in one.items() if k != sig}, NEW, T, 'id and timestamp only'),
        case('no-id', BODY, {k: v for k, v in one.items() if k != events.WEBHOOK_ID_HEADER}, NEW, T, 'timestamp and signature only'),
        case('timestamp-not-a-number', BODY, {**one, events.WEBHOOK_TIMESTAMP_HEADER: 'soon'}, NEW, T, 'webhook-timestamp is not an integer'),
        case('both-schemes', BODY, signed, NEW, T, 'as deliveries are sent until the older header is retired'),
        case('no-fallback-past-a-bad-standard-signature', BODY, {**signed, sig: one[sig].replace('v1,', 'v1,A')}, NEW, T,
             'with any Standard Webhooks header present only those count, so a valid Pulzr-Signature does not rescue it'),
        case('legacy-valid', BODY, legacy(signed), NEW, T + 5, 'Pulzr-Signature alone, verified by the fallback'),
        case('legacy-rotation-old-secret', BODY, legacy(rotated), OLD, T, 'two v1 in Pulzr-Signature; receiver has the old secret'),
        case('legacy-expired', BODY, legacy(signed), NEW, T + 301, 'Pulzr-Signature past tolerance'),
        case('legacy-wrong-secret', BODY, legacy(signed), OTHER, T, 'Pulzr-Signature for a different secret'),
        case('legacy-malformed', BODY, {events.LEGACY_SIGNATURE_HEADER: 'not a signature'}, NEW, T, 'not key=value pairs'),
        case('no-headers', BODY, {}, NEW, T, 'nothing signed'),
    ]
    return {
        'generatedBy': 'sdk/fixtures/generate.py from shared/events.py',
        'headers': {
            'id': events.WEBHOOK_ID_HEADER,
            'timestamp': events.WEBHOOK_TIMESTAMP_HEADER,
            'signature': events.WEBHOOK_SIGNATURE_HEADER,
            'legacy': events.LEGACY_SIGNATURE_HEADER,
        },
        'cases': out,
    }


def render():
    return json.dumps(vectors(), indent=2, ensure_ascii=False) + '\n'


if __name__ == '__main__':
    text = render()
    if '--check' in sys.argv:
        current = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
        if current != text:
            print('sdk/fixtures/webhook-signatures.json is stale: run python sdk/fixtures/generate.py')
            sys.exit(1)
        print('webhook fixtures: ok')
    else:
        with open(OUT, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f'wrote {OUT}')
