from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RadioChangeDataRadio")


@_attrs_define
class RadioChangeDataRadio:
    """
    Attributes:
        id (str | Unset):
        bus (str | Unset):
        port (None | str | Unset):
        adapter (None | str | Unset):
        label (str | Unset):
        protocol (None | str | Unset):
        ncp (None | str | Unset):
        firmware (None | str | Unset):
        state (None | str | Unset):
        use (None | str | Unset):
    """

    id: str | Unset = UNSET
    bus: str | Unset = UNSET
    port: None | str | Unset = UNSET
    adapter: None | str | Unset = UNSET
    label: str | Unset = UNSET
    protocol: None | str | Unset = UNSET
    ncp: None | str | Unset = UNSET
    firmware: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    use: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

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
        else:
            protocol = self.protocol

        ncp: None | str | Unset
        if isinstance(self.ncp, Unset):
            ncp = UNSET
        else:
            ncp = self.ncp

        firmware: None | str | Unset
        if isinstance(self.firmware, Unset):
            firmware = UNSET
        else:
            firmware = self.firmware

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        use: None | str | Unset
        if isinstance(self.use, Unset):
            use = UNSET
        else:
            use = self.use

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
        if ncp is not UNSET:
            field_dict["ncp"] = ncp
        if firmware is not UNSET:
            field_dict["firmware"] = firmware
        if state is not UNSET:
            field_dict["state"] = state
        if use is not UNSET:
            field_dict["use"] = use

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        bus = d.pop("bus", UNSET)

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

        def _parse_protocol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        protocol = _parse_protocol(d.pop("protocol", UNSET))

        def _parse_ncp(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ncp = _parse_ncp(d.pop("ncp", UNSET))

        def _parse_firmware(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        firmware = _parse_firmware(d.pop("firmware", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_use(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        use = _parse_use(d.pop("use", UNSET))

        radio_change_data_radio = cls(
            id=id,
            bus=bus,
            port=port,
            adapter=adapter,
            label=label,
            protocol=protocol,
            ncp=ncp,
            firmware=firmware,
            state=state,
            use=use,
        )

        radio_change_data_radio.additional_properties = d
        return radio_change_data_radio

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
