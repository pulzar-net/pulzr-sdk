"""Signature verification against the vectors the server's own code made.

sdk/fixtures/webhook-signatures.json is generated from shared/events.py
(`sign` for the headers, `verify` for the expected answer), so a pass here
means this SDK agrees with what event-dispatch actually sends, not with a
reading of the docs: the Standard Webhooks headers, and `Pulzr-Signature`
alone for the fallback.
"""

from __future__ import annotations

import base64
import json
import os
import unittest
from datetime import datetime, timezone
from email.message import Message

from standardwebhooks import Webhook

import pulzr
from pulzr import webhooks
from support import body_of, client, ok

FIXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'fixtures',
                        'webhook-signatures.json')


def load():
    with open(FIXTURES, encoding='utf-8') as f:
        return json.load(f)


def named(name):
    return next(c for c in load()['cases'] if c['name'] == name)


def body(case):
    return base64.b64decode(case['bodyBase64'])


class Vectors(unittest.TestCase):
    def test_the_fixtures_name_these_headers(self):
        fixture = load()
        self.assertEqual(fixture['headers'], {
            'id': webhooks.WEBHOOK_ID_HEADER, 'timestamp': webhooks.WEBHOOK_TIMESTAMP_HEADER,
            'signature': webhooks.WEBHOOK_SIGNATURE_HEADER, 'legacy': webhooks.SIGNATURE_HEADER})
        self.assertGreaterEqual(len(fixture['cases']), 24)

    def test_every_case(self):
        for case in load()['cases']:
            with self.subTest(case['name']):
                got = webhooks.verify_signature(case['secret'], body(case), case['headers'],
                                                tolerance=case['tolerance'], now=case['now'])
                self.assertIs(got, case['valid'], case['note'])

    def test_every_case_with_a_rotation_pair(self):
        # A receiver holding two secrets accepts whatever either accepts.
        other = 'whsec_' + '00' * 24
        for case in load()['cases']:
            with self.subTest(case['name']):
                got = webhooks.verify_signature([other, case['secret']], body(case), case['headers'],
                                                tolerance=case['tolerance'], now=case['now'])
                self.assertIs(got, case['valid'])

    def test_every_case_from_a_framework_header_object(self):
        # http.server's headers: a Message, case-insensitive, str bodies.
        for case in load()['cases']:
            with self.subTest(case['name']):
                message = Message()
                for k, v in case['headers'].items():
                    message[k] = v
                got = webhooks.verify_signature(case['secret'], body(case).decode(), message,
                                                tolerance=case['tolerance'], now=case['now'])
                self.assertIs(got, case['valid'])

    def test_the_old_call_with_the_header_value(self):
        # verify_signature(secret, body, request.headers.get('Pulzr-Signature'))
        case = named('legacy-valid')
        header = case['headers'][webhooks.SIGNATURE_HEADER]
        self.assertTrue(webhooks.verify_signature(case['secret'], body(case), header, now=case['now']))
        self.assertFalse(webhooks.verify_signature(case['secret'], body(case), header, now=case['now'] + 301))

    def test_the_spec_library_agrees(self):
        # What a receiver using standardwebhooks directly would conclude, at
        # the delivery's own time (its verify reads the wall clock).
        case = named('both-schemes')
        timestamp = int(case['headers'][webhooks.WEBHOOK_TIMESTAMP_HEADER])
        expected = Webhook(case['secret']).sign(case['headers'][webhooks.WEBHOOK_ID_HEADER],
                                                datetime.fromtimestamp(timestamp, timezone.utc),
                                                body(case))
        self.assertEqual(case['headers'][webhooks.WEBHOOK_SIGNATURE_HEADER], expected)

    def test_construct_event(self):
        case = named('valid')
        event = webhooks.construct_event(case['secret'], body(case), case['headers'], now=case['now'])
        self.assertEqual(event['type'], 'uplink.received')
        self.assertEqual(event['subject'], 'a84041000181c061')

    def test_construct_event_refuses(self):
        for name in ('tampered-body', 'no-fallback-past-a-bad-standard-signature', 'no-headers'):
            case = named(name)
            with self.subTest(name), self.assertRaises(pulzr.SignatureVerificationError):
                webhooks.construct_event(case['secret'], body(case), case['headers'], now=case['now'])

    def test_signed_headers_match_the_server(self):
        case = named('rotation-old-secret')
        rotated = named('legacy-rotation-old-secret')
        timestamp = int(case['headers'][webhooks.WEBHOOK_TIMESTAMP_HEADER])
        new = 'whsec_' + '1f' * 24
        made = webhooks.signed_headers([new, case['secret']], body(case),
                                       case['headers'][webhooks.WEBHOOK_ID_HEADER], timestamp)
        self.assertEqual(made, {**case['headers'], **rotated['headers']})
        self.assertEqual(webhooks.sign([new, case['secret']], body(case), timestamp),
                         rotated['headers'][webhooks.SIGNATURE_HEADER])

    def test_garbage_is_false_not_an_exception(self):
        for headers in (None, '', 't=', 'v1=ab,t=1', 't=1,v1=é', ',,,', {},
                        {'webhook-id': 'x', 'webhook-timestamp': '1', 'webhook-signature': 'v1,é'},
                        {'webhook-id': 'x', 'webhook-timestamp': '1e3', 'webhook-signature': 'v1,a'},
                        {'webhook-id': 'x', 'webhook-timestamp': '1', 'webhook-signature': ''}):
            with self.subTest(headers):
                self.assertFalse(webhooks.verify_signature('whsec_x', b'{}', headers, now=1))

    def test_top_level_names(self):
        self.assertIs(pulzr.verify_signature, webhooks.verify_signature)
        self.assertIs(pulzr.construct_event, webhooks.construct_event)


class Endpoints(unittest.TestCase):
    def test_routes(self):
        wid = '6f1c1a8e-0d7e-4f57-9a43-0d0f0c6f2f10'
        c, script, _ = client([
            ok({'id': wid, 'secret': 'whsec_abc'}, 201),
            ok({'id': wid, 'secret': 'whsec_new', 'previousSecretExpiresAt': 'x'}),
            ok({'deliveryId': 'd1', 'eventId': 'evt_1'}, 202),
            ok({'result': [{'id': 'd1'}]}),
            ok({'id': 'd1', 'status': 'pending'}, 202),
        ])
        made = c.webhooks.create('https://example.com/hook', ['device.offline'],
                                 description='Pager')
        self.assertEqual(made['secret'], 'whsec_abc')
        c.webhooks.rotate_secret(wid)
        c.webhooks.test(wid)
        self.assertEqual(c.webhooks.deliveries(wid, status='failed'), [{'id': 'd1'}])
        c.webhooks.retry_delivery('d1')
        self.assertEqual([(r.method, r.url.path) for r in script.requests], [
            ('POST', '/api/v1/webhooks'),
            ('POST', f'/api/v1/webhooks/{wid}/rotate-secret'),
            ('POST', f'/api/v1/webhooks/{wid}/test'),
            ('GET', f'/api/v1/webhooks/{wid}/deliveries'),
            ('POST', '/api/v1/webhooks/deliveries/d1/retry'),
        ])
        self.assertEqual(body_of(script.requests[0]), {'url': 'https://example.com/hook',
                                                       'eventTypes': ['device.offline'],
                                                       'description': 'Pager'})


if __name__ == '__main__':
    unittest.main()
