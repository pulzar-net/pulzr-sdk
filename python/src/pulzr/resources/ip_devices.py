"""IP devices: their settings, as the device last reported them, and proposing a change."""

from __future__ import annotations

from typing import Any, Dict, Optional

from .._client import compact, path
from . import Resource


class IpDevices(Resource):
    def settings(self, dev_eui: str) -> Dict[str, Any]:
        """`{values, reportedAt, version, by, schema, editable}`: what the
        device reported, its type's schema, and the keys the caller may change."""
        return self._client.request('GET', path('/api/v1/ip-devices', dev_eui, 'settings'))

    def propose_settings(self, dev_eui: str, values: Dict[str, Any], *,
                         actor: Optional[str] = None) -> Dict[str, Any]:
        """Send a settings.set command; the device's answer lands on the
        returned command row."""
        return self._client.request('POST', path('/api/v1/ip-devices', dev_eui, 'settings'),
                                    json=compact(values=values, actor=actor))
