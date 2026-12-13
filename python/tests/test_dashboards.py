"""dashboards.device_board: the type's board found from the device, each field
query run bound to it, the datasource's own options applied here, and nothing
of the query left in what it returns."""

from __future__ import annotations

import json
import unittest

from support import body_of, client, ok

EUI = '0280e1fffe9c0f3f'
SPEC = {
    'display': {'name': 'Live view'}, 'duration': '24h',
    'panels': {
        'temp': {'spec': {'display': {'name': 'Temperature'}, 'plugin': {'kind': 'PulzrTimeSeriesChart', 'spec': {}},
                          'queries': [{'spec': {'plugin': {'kind': 'PulzrFieldQuery', 'spec': {
                              'fields': ['leaf.t'], 'devices': '$device', 'names': {'leaf.t': 'Leaf'},
                              'scale': 1.8, 'offset': 32}}}}]}},
        'mode': {'spec': {'display': {'name': 'Mode'}, 'plugin': {'kind': 'StatChart', 'spec': {}},
                          'queries': [{'spec': {'plugin': {'kind': 'PulzrFieldQuery', 'spec': {'fields': ['sys.mode']}}}}]}},
        'sql': {'spec': {'display': {'name': 'SQL'}, 'plugin': {'kind': 'Table', 'spec': {}},
                         'queries': [{'spec': {'plugin': {'kind': 'PulzrSqlQuery', 'spec': {'sql': 'select 1'}}}}]}},
    },
    'layouts': [{'spec': {'items': [
        {'x': 0, 'y': 3, 'width': 24, 'height': 9, 'content': {'$ref': '#/spec/panels/temp'}},
        {'x': 0, 'y': 0, 'width': 6, 'height': 3, 'content': {'$ref': '#/spec/panels/mode'}},
    ]}}],
}


def answer(request):
    q = body_of(request)['query']
    if q['fields'] == ['leaf.t']:
        return ok({'keys': ['leaf.t'], 'series': [{'t': '2026-12-13T00:00:00Z', 'leaf.t': 20.0}]})
    return ok({'keys': ['sys.mode'], 'series': [],
               'latest': {'sys.mode': {'value': 1, 'time': '2026-12-13T00:05:00Z'}}})


class DeviceBoard(unittest.TestCase):
    def test_board(self):
        c, script, _ = client([ok({'ip': {'deviceTypeId': 'dt1'}}),
                               ok({'result': [{'name': 'week', 'spec': {}}, {'name': 'live', 'spec': SPEC}]}),
                               answer, answer])
        board = c.dashboards.device_board(EUI, 'live')
        self.assertEqual(script.requests[1].url.path, '/api/v1/device-types/dt1/dashboards')
        sent = [body_of(r) for r in script.requests[2:]]
        for b in sent:
            self.assertEqual(b['query']['devices'], [EUI])
            self.assertNotIn('names', b['query'])
            self.assertNotIn('scale', b['query'])
            self.assertEqual(b['timeRange'], {'from': 'now-24h'})
        self.assertEqual([p['key'] for p in board['panels']], ['mode', 'temp', 'sql'])
        mode, temp, sql = board['panels']
        self.assertEqual(temp['layout'], {'x': 0, 'y': 3, 'w': 24, 'h': 9})
        self.assertEqual(temp['queries'][0]['series'][0], {'name': 'leaf.t', 'label': 'Leaf', 'values': [68.0]})
        self.assertEqual(mode['queries'][0]['series'][0]['now']['value'], 1)
        self.assertNotIn('values', mode['queries'][0]['series'][0])
        self.assertIn('error', sql)
        self.assertEqual(sql['layout'], {'x': 0, 'y': 12, 'w': 24, 'h': 6})  # not in the layout: under it
        self.assertNotIn(EUI, json.dumps(board))
        self.assertNotIn('leaf.t"', json.dumps(board).replace('"name": "leaf.t"', ''))

    def test_panels_filter(self):
        c, script, _ = client([answer])
        board = c.dashboards.resolve(SPEC, [EUI], panels=['temp'], duration='7d')
        self.assertEqual([p['key'] for p in board['panels']], ['temp'])
        self.assertEqual(body_of(script.requests[0])['timeRange'], {'from': 'now-7d'})


class IpDevicesAndActor(unittest.TestCase):
    def test_routes(self):
        c, script, _ = client([ok({'values': {}}), ok({'id': 7}, 202), ok({'id': 8}, 201)])
        c.ip_devices.settings(EUI)
        c.ip_devices.propose_settings(EUI, {'t': 21}, actor='Farm desk')
        c.devices.commands.send(EUI, 'mode.set', {'mode': 'auto'}, actor='Farm desk')
        self.assertEqual(script.requests[0].url.path, f'/api/v1/ip-devices/{EUI}/settings')
        self.assertEqual(body_of(script.requests[1]), {'values': {'t': 21}, 'actor': 'Farm desk'})
        self.assertEqual(body_of(script.requests[2]), {'params': {'mode': 'auto'}, 'actor': 'Farm desk'})


if __name__ == '__main__':
    unittest.main()
