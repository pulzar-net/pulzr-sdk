from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.adapter_discovery_protocol import (
    AdapterDiscoveryProtocol,
    check_adapter_discovery_protocol,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adapter_discovery_identified import AdapterDiscoveryIdentified
    from ..models.adapter_discovery_last_message import AdapterDiscoveryLastMessage


T = TypeVar("T", bound="AdapterDiscovery")


@_attrs_define
class AdapterDiscovery:
    """
    Attributes:
        device_key (str | Unset):
        adapter (str | Unset): edge-<gateway EUI> or dev-<IP device EUI>.
        gateway_id (None | str | Unset): The gateway, for an edge- adapter.
        ip_device_eui (None | str | Unset): The IP device, for a dev- adapter.
        protocol (AdapterDiscoveryProtocol | Unset):
        first_seen (datetime.datetime | Unset):
        last_seen (datetime.datetime | Unset):
        messages (int | Unset):
        last_message (AdapterDiscoveryLastMessage | Unset): The newest message as received, with its kind.
        identified (AdapterDiscoveryIdentified | None | Unset): What a Zigbee or Z-Wave device was identified as from
            its interview, in a device library; added without a type, it gets this one, imported.
    """

    device_key: str | Unset = UNSET
    adapter: str | Unset = UNSET
    gateway_id: None | str | Unset = UNSET
    ip_device_eui: None | str | Unset = UNSET
    protocol: AdapterDiscoveryProtocol | Unset = UNSET
    first_seen: datetime.datetime | Unset = UNSET
    last_seen: datetime.datetime | Unset = UNSET
    messages: int | Unset = UNSET
    last_message: AdapterDiscoveryLastMessage | Unset = UNSET
    identified: AdapterDiscoveryIdentified | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.adapter_discovery_identified import AdapterDiscoveryIdentified  # noqa: PLC0415

        device_key = self.device_key

        adapter = self.adapter

        gateway_id: None | str | Unset
        if isinstance(self.gateway_id, Unset):
            gateway_id = UNSET
        else:
            gateway_id = self.gateway_id

        ip_device_eui: None | str | Unset
        if isinstance(self.ip_device_eui, Unset):
            ip_device_eui = UNSET
        else:
            ip_device_eui = self.ip_device_eui

        protocol: str | Unset = UNSET
        if not isinstance(self.protocol, Unset):
            protocol = self.protocol

        first_seen: str | Unset = UNSET
        if not isinstance(self.first_seen, Unset):
            first_seen = self.first_seen.isoformat()

        last_seen: str | Unset = UNSET
        if not isinstance(self.last_seen, Unset):
            last_seen = self.last_seen.isoformat()

        messages = self.messages

        last_message: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_message, Unset):
            last_message = self.last_message.to_dict()

        identified: dict[str, Any] | None | Unset
        if isinstance(self.identified, Unset):
            identified = UNSET
        elif isinstance(self.identified, AdapterDiscoveryIdentified):
            identified = self.identified.to_dict()
        else:
            identified = self.identified

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device_key is not UNSET:
            field_dict["deviceKey"] = device_key
        if adapter is not UNSET:
            field_dict["adapter"] = adapter
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if ip_device_eui is not UNSET:
            field_dict["ipDeviceEui"] = ip_device_eui
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if first_seen is not UNSET:
            field_dict["firstSeen"] = first_seen
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if messages is not UNSET:
            field_dict["messages"] = messages
        if last_message is not UNSET:
            field_dict["lastMessage"] = last_message
        if identified is not UNSET:
            field_dict["identified"] = identified

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.adapter_discovery_identified import AdapterDiscoveryIdentified  # noqa: PLC0415
        from ..models.adapter_discovery_last_message import AdapterDiscoveryLastMessage  # noqa: PLC0415

        d = dict(src_dict)
        device_key = d.pop("deviceKey", UNSET)

        adapter = d.pop("adapter", UNSET)

        def _parse_gateway_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId", UNSET))

        def _parse_ip_device_eui(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_device_eui = _parse_ip_device_eui(d.pop("ipDeviceEui", UNSET))

        _protocol = d.pop("protocol", UNSET)
        protocol: AdapterDiscoveryProtocol | Unset
        if isinstance(_protocol, Unset):
            protocol = UNSET
        else:
            protocol = check_adapter_discovery_protocol(_protocol)

        _first_seen = d.pop("firstSeen", UNSET)
        first_seen: datetime.datetime | Unset
        if isinstance(_first_seen, Unset):
            first_seen = UNSET
        else:
            first_seen = datetime.datetime.fromisoformat(_first_seen)

        _last_seen = d.pop("lastSeen", UNSET)
        last_seen: datetime.datetime | Unset
        if isinstance(_last_seen, Unset):
            last_seen = UNSET
        else:
            last_seen = datetime.datetime.fromisoformat(_last_seen)

        messages = d.pop("messages", UNSET)

        _last_message = d.pop("lastMessage", UNSET)
        last_message: AdapterDiscoveryLastMessage | Unset
        if isinstance(_last_message, Unset):
            last_message = UNSET
        else:
            last_message = AdapterDiscoveryLastMessage.from_dict(_last_message)

        def _parse_identified(
            data: object,
        ) -> AdapterDiscoveryIdentified | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                identified_type_0 = AdapterDiscoveryIdentified.from_dict(data)

                return identified_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AdapterDiscoveryIdentified | None | Unset, data)

        identified = _parse_identified(d.pop("identified", UNSET))

        adapter_discovery = cls(
            device_key=device_key,
            adapter=adapter,
            gateway_id=gateway_id,
            ip_device_eui=ip_device_eui,
            protocol=protocol,
            first_seen=first_seen,
            last_seen=last_seen,
            messages=messages,
            last_message=last_message,
            identified=identified,
        )

        adapter_discovery.additional_properties = d
        return adapter_discovery

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
