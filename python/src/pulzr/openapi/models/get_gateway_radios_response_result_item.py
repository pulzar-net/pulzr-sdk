from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_gateway_radios_response_result_item_bus import (
    GetGatewayRadiosResponseResultItemBus,
    check_get_gateway_radios_response_result_item_bus,
)
from ..models.get_gateway_radios_response_result_item_probe_type_0 import (
    GetGatewayRadiosResponseResultItemProbeType0,
    check_get_gateway_radios_response_result_item_probe_type_0,
)
from ..models.get_gateway_radios_response_result_item_protocol_type_0 import (
    GetGatewayRadiosResponseResultItemProtocolType0,
    check_get_gateway_radios_response_result_item_protocol_type_0,
)
from ..models.get_gateway_radios_response_result_item_state import (
    GetGatewayRadiosResponseResultItemState,
    check_get_gateway_radios_response_result_item_state,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGatewayRadiosResponseResultItem")


@_attrs_define
class GetGatewayRadiosResponseResultItem:
    """
    Attributes:
        id (str | Unset): Stable across unplug and replug, e.g. usb-10c4_ea60-9e2adbd1.
        bus (GetGatewayRadiosResponseResultItemBus | Unset):
        port (None | str | Unset):
        adapter (None | str | Unset): The adapter's id in PulzrOS's table; null when it could not be named.
        label (str | Unset):
        protocol (GetGatewayRadiosResponseResultItemProtocolType0 | None | Unset):
        firmware (None | str | Unset):
        probe (GetGatewayRadiosResponseResultItemProbeType0 | None | Unset):
        use (Literal['modbus'] | None | Unset):
        state (GetGatewayRadiosResponseResultItemState | Unset): in-use is a Bluetooth adapter the gateway's Bluetooth
            runs on; failed is one plugged in that would not start, even after a reset.
        first_seen (datetime.datetime | Unset):
        last_seen (datetime.datetime | Unset):
        missing_since (datetime.datetime | None | Unset):
    """

    id: str | Unset = UNSET
    bus: GetGatewayRadiosResponseResultItemBus | Unset = UNSET
    port: None | str | Unset = UNSET
    adapter: None | str | Unset = UNSET
    label: str | Unset = UNSET
    protocol: GetGatewayRadiosResponseResultItemProtocolType0 | None | Unset = UNSET
    firmware: None | str | Unset = UNSET
    probe: GetGatewayRadiosResponseResultItemProbeType0 | None | Unset = UNSET
    use: Literal["modbus"] | None | Unset = UNSET
    state: GetGatewayRadiosResponseResultItemState | Unset = UNSET
    first_seen: datetime.datetime | Unset = UNSET
    last_seen: datetime.datetime | Unset = UNSET
    missing_since: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        bus: str | Unset = UNSET
        if not isinstance(self.bus, Unset):
            bus = self.bus

        port: None | str | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        adapter: None | str | Unset
        if isinstance(self.adapter, Unset):
            adapter = UNSET
        else:
            adapter = self.adapter

        label = self.label

        protocol: None | str | Unset
        if isinstance(self.protocol, Unset):
            protocol = UNSET
        elif isinstance(self.protocol, str):
            protocol = self.protocol
        else:
            protocol = self.protocol

        firmware: None | str | Unset
        if isinstance(self.firmware, Unset):
            firmware = UNSET
        else:
            firmware = self.firmware

        probe: None | str | Unset
        if isinstance(self.probe, Unset):
            probe = UNSET
        elif isinstance(self.probe, str):
            probe = self.probe
        else:
            probe = self.probe

        use: Literal["modbus"] | None | Unset
        if isinstance(self.use, Unset):
            use = UNSET
        else:
            use = self.use

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        first_seen: str | Unset = UNSET
        if not isinstance(self.first_seen, Unset):
            first_seen = self.first_seen.isoformat()

        last_seen: str | Unset = UNSET
        if not isinstance(self.last_seen, Unset):
            last_seen = self.last_seen.isoformat()

        missing_since: None | str | Unset
        if isinstance(self.missing_since, Unset):
            missing_since = UNSET
        elif isinstance(self.missing_since, datetime.datetime):
            missing_since = self.missing_since.isoformat()
        else:
            missing_since = self.missing_since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if bus is not UNSET:
            field_dict["bus"] = bus
        if port is not UNSET:
            field_dict["port"] = port
        if adapter is not UNSET:
            field_dict["adapter"] = adapter
        if label is not UNSET:
            field_dict["label"] = label
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if firmware is not UNSET:
            field_dict["firmware"] = firmware
        if probe is not UNSET:
            field_dict["probe"] = probe
        if use is not UNSET:
            field_dict["use"] = use
        if state is not UNSET:
            field_dict["state"] = state
        if first_seen is not UNSET:
            field_dict["firstSeen"] = first_seen
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if missing_since is not UNSET:
            field_dict["missingSince"] = missing_since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _bus = d.pop("bus", UNSET)
        bus: GetGatewayRadiosResponseResultItemBus | Unset
        if isinstance(_bus, Unset):
            bus = UNSET
        else:
            bus = check_get_gateway_radios_response_result_item_bus(_bus)

        def _parse_port(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        def _parse_adapter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        adapter = _parse_adapter(d.pop("adapter", UNSET))

        label = d.pop("label", UNSET)

        def _parse_protocol(
            data: object,
        ) -> GetGatewayRadiosResponseResultItemProtocolType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                protocol_type_0 = (
                    check_get_gateway_radios_response_result_item_protocol_type_0(data)
                )

                return protocol_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetGatewayRadiosResponseResultItemProtocolType0 | None | Unset, data
            )

        protocol = _parse_protocol(d.pop("protocol", UNSET))

        def _parse_firmware(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        firmware = _parse_firmware(d.pop("firmware", UNSET))

        def _parse_probe(
            data: object,
        ) -> GetGatewayRadiosResponseResultItemProbeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                probe_type_0 = (
                    check_get_gateway_radios_response_result_item_probe_type_0(data)
                )

                return probe_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetGatewayRadiosResponseResultItemProbeType0 | None | Unset, data
            )

        probe = _parse_probe(d.pop("probe", UNSET))

        def _parse_use(data: object) -> Literal["modbus"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            use_type_0 = cast(Literal["modbus"], data)
            if use_type_0 != "modbus":
                raise ValueError(
                    f"use_type_0 must match const 'modbus', got '{use_type_0}'"
                )
            return use_type_0
            return cast(Literal["modbus"] | None | Unset, data)

        use = _parse_use(d.pop("use", UNSET))

        _state = d.pop("state", UNSET)
        state: GetGatewayRadiosResponseResultItemState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_get_gateway_radios_response_result_item_state(_state)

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

        def _parse_missing_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                missing_since_type_0 = datetime.datetime.fromisoformat(data)

                return missing_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        missing_since = _parse_missing_since(d.pop("missingSince", UNSET))

        get_gateway_radios_response_result_item = cls(
            id=id,
            bus=bus,
            port=port,
            adapter=adapter,
            label=label,
            protocol=protocol,
            firmware=firmware,
            probe=probe,
            use=use,
            state=state,
            first_seen=first_seen,
            last_seen=last_seen,
            missing_since=missing_since,
        )

        get_gateway_radios_response_result_item.additional_properties = d
        return get_gateway_radios_response_result_item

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
