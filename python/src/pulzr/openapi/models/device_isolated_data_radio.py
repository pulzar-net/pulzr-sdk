from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_isolated_data_radio_protocol_type_0 import (
    DeviceIsolatedDataRadioProtocolType0,
    check_device_isolated_data_radio_protocol_type_0,
)

T = TypeVar("T", bound="DeviceIsolatedDataRadio")


@_attrs_define
class DeviceIsolatedDataRadio:
    """
    Attributes:
        id (str):
        label (None | str):
        protocol (DeviceIsolatedDataRadioProtocolType0 | None):
    """

    id: str
    label: None | str
    protocol: DeviceIsolatedDataRadioProtocolType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        label: None | str
        label = self.label

        protocol: None | str
        if isinstance(self.protocol, str):
            protocol = self.protocol
        else:
            protocol = self.protocol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "label": label,
                "protocol": protocol,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))

        def _parse_protocol(
            data: object,
        ) -> DeviceIsolatedDataRadioProtocolType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                protocol_type_0 = check_device_isolated_data_radio_protocol_type_0(data)

                return protocol_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceIsolatedDataRadioProtocolType0 | None, data)

        protocol = _parse_protocol(d.pop("protocol"))

        device_isolated_data_radio = cls(
            id=id,
            label=label,
            protocol=protocol,
        )

        device_isolated_data_radio.additional_properties = d
        return device_isolated_data_radio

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
