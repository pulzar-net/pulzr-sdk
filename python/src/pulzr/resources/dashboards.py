"""Dashboards: a device type's boards (Perses JSON), and a board with its data.

    board = client.dashboards.device_board('0280e1fffe9c0f3f', 'live')

gives a resolved board: every panel in the board's layout with its options and
its queries already answered, bound to that device. It carries no query,
field list or device id, so a site can hand it to a browser as it is, and
`@pulzr/sdk/board` draws it in the site's own look:

    {'title': 'Live view', 'duration': '24h', 'panels': [
        {'key': 'temperature', 'kind': 'PulzrTimeSeriesChart', 'title': 'Temperature',
         'layout': {'x': 0, 'y': 19, 'w': 24, 'h': 9}, 'spec': {...the plugin's options},
         'queries': [{'t': [epoch, ...], 'series': [
             {'name': 'leaf.t', 'label': 'Leaf', 'values': [...], 'now': {'value', 'at', 'since'}},
             {'name': '__lo', 'label': '__lo', 'band': 'lo', 'values': [...]}]}]},
        ...]}

A panel whose query Pulzr could not answer carries `error` instead of data.
Only PulzrFieldQuery queries run here, as the Pulzr datasource runs them:
`names`, `scale` and `offset` are applied after the answer, `devices` is the
bound device.
"""

from __future__ import annotations

import concurrent.futures
import datetime
from typing import Any, Dict, Iterable, List, Optional

from .._client import path
from ..errors import PulzrError
from . import Resource

# The datasource's own options, applied here rather than sent to net-api.
_LOCAL = ('names', 'scale', 'offset', 'datasource', 'positions', 'devices')
FIELD_QUERY = 'PulzrFieldQuery'


def _epoch(iso: str) -> int:
    return int(datetime.datetime.fromisoformat(iso.replace('Z', '+00:00')).timestamp())


def layout_of(spec: Dict[str, Any]) -> Dict[str, Dict[str, int]]:
    """Each panel's grid place, by key: x and w across 24 columns, y and h in rows."""
    out: Dict[str, Dict[str, int]] = {}
    for layout in spec.get('layouts') or []:
        for item in (layout.get('spec') or {}).get('items') or []:
            key = str((item.get('content') or {}).get('$ref', '')).rsplit('/', 1)[-1]
            out.setdefault(key, {'x': item.get('x', 0), 'y': item.get('y', 0),
                                 'w': item.get('width', 24), 'h': item.get('height', 6)})
    return out


def series_of(query: Dict[str, Any], got: Dict[str, Any], keep_values: bool) -> Dict[str, Any]:
    """net-api's answer with the query's names, scale and offset applied."""
    names = query.get('names') or {}
    scale, offset = query.get('scale'), query.get('offset')

    def conv(v: Any) -> Any:
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not (scale or offset):
            return v
        return round(v * (scale or 1) + (offset or 0), 4)

    points = got.get('series') or []
    latest = got.get('latest') or {}
    keys = [(k, None) for k in got.get('keys') or []]
    if got.get('band'):
        keys += [('__lo', 'lo'), ('__hi', 'hi')]
    series = []
    for key, band in keys:
        s: Dict[str, Any] = {'name': key, 'label': names.get(key, key)}
        if band:
            s['band'] = band
        if keep_values or band:
            s['values'] = [conv(p.get(key)) for p in points]
        now = latest.get(key)
        if now:
            s['now'] = {'value': conv(now.get('value')), 'at': now.get('time') and _epoch(now['time']),
                        'since': now.get('since') and _epoch(now['since'])}
        series.append(s)
    return {'t': [_epoch(p['t']) for p in points] if keep_values or got.get('band') else [],
            'series': series}


class Dashboards(Resource):
    def for_device_type(self, device_type_id: str) -> List[Dict[str, Any]]:
        """The boards a device type's package ships: `name`, `title`, `spec`."""
        return self._client.request(
            'GET', path('/api/v1/device-types', device_type_id, 'dashboards'))['result']

    def for_device(self, dev_eui: str, name: Optional[str] = None) -> Dict[str, Any]:
        """The spec of the board `name` (the package's file name, e.g. `live`)
        of a device's type; its first board when `name` is None. Needs a key
        with Device types: Read."""
        detail = self._client.request('GET', path('/api/v1/data/devices', dev_eui)) or {}
        type_id = (detail.get('ip') or {}).get('deviceTypeId') or (detail.get('deviceType') or {}).get('id')
        if not type_id:
            raise ValueError(f'Pulzr names no device type for {dev_eui}')
        boards = self.for_device_type(type_id)
        board = next((b for b in boards if name is None or b.get('name') == name), None)
        if not board or not isinstance(board.get('spec'), dict):
            raise ValueError(f'the device type of {dev_eui} has no board {name or ""}'.rstrip())
        return board['spec']

    def resolve(self, spec: Dict[str, Any], devices: Iterable[str], *,
                panels: Optional[Iterable[str]] = None, duration: Optional[str] = None,
                workers: int = 4) -> Dict[str, Any]:
        """A board with its data: each panel (or only those keyed in `panels`)
        with its queries answered for `devices` over `duration` (the board's
        own, else 24h). See the module's doc for the shape."""
        devices = list(devices)
        duration = duration or spec.get('duration') or '24h'
        places = layout_of(spec)
        bottom = max((p['y'] + p['h'] for p in places.values()), default=0)
        for key in spec.get('panels') or {}:
            if key not in places:   # a panel the layout doesn't place goes under it
                places[key] = {'x': 0, 'y': bottom, 'w': 24, 'h': 6}
                bottom += 6
        wanted = None if panels is None else list(panels)
        keys = wanted if wanted is not None else sorted(
            spec.get('panels') or {}, key=lambda k: (places[k]['y'], places[k]['x']))
        out: List[Dict[str, Any]] = []
        jobs = []
        for key in keys:
            panel = ((spec.get('panels') or {}).get(key) or {}).get('spec')
            if not panel:
                continue
            plugin = panel.get('plugin') or {}
            kind, options = plugin.get('kind'), plugin.get('spec') or {}
            timeseries = kind == 'PulzrTimeSeriesChart'
            keep = timeseries or bool(options.get('sparkline'))
            item = {'key': key, 'kind': kind, 'title': (panel.get('display') or {}).get('name') or '',
                    'layout': places[key], 'spec': options, 'queries': []}
            for i, q in enumerate(panel.get('queries') or []):
                qp = ((q.get('spec') or {}).get('plugin') or {})
                item['queries'].append(None)
                if qp.get('kind') != FIELD_QUERY:
                    item['error'] = f'{qp.get("kind")} queries are not resolved here'
                    continue
                jobs.append((item, i, qp.get('spec') or {}, keep, not timeseries))
            out.append(item)

        def run(job):
            _, _, q, keep, latest = job
            body = {'query': {**{k: v for k, v in q.items() if k not in _LOCAL}, 'devices': devices},
                    'timeRange': {'from': 'now-' + duration}, 'latest': latest}
            return series_of(q, self._client.request('POST', '/api/v1/data/query', json=body) or {}, keep)

        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
            for job, fut in [(j, pool.submit(run, j)) for j in jobs]:
                try:
                    job[0]['queries'][job[1]] = fut.result()
                except (PulzrError, KeyError, ValueError, TypeError) as e:
                    job[0]['error'] = str(e)[:200] or type(e).__name__
        for item in out:
            if 'error' in item:
                item['queries'] = []
        return {'title': (spec.get('display') or {}).get('name'), 'duration': duration, 'panels': out}

    def device_board(self, dev_eui: str, name: Optional[str] = None, *,
                     panels: Optional[Iterable[str]] = None, duration: Optional[str] = None) -> Dict[str, Any]:
        """`for_device` and `resolve` in one: the board `name` of a device's
        type, with its data for that device."""
        return self.resolve(self.for_device(dev_eui, name), [dev_eui], panels=panels, duration=duration)
