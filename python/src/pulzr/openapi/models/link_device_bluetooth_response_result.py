from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LinkDeviceBluetoothResponseResult")


@_attrs_define
class LinkDeviceBluetoothResponseResult:
    """
    Attributes:
        dev_eui (str | Unset):
        mac (str | Unset):
        min_rssi (int | None | Unset):
    """

    dev_eui: str | Unset = UNSET
    mac: str | Unset = UNSET
    min_rssi: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        mac = self.mac

        min_rssi: int | None | Unset
        if isinstance(self.min_rssi, Unset):
            min_rssi = UNSET
        else:
            min_rssi = self.min_rssi

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if mac is not UNSET:
            field_dict["mac"] = mac
        if min_rssi is not UNSET:
            field_dict["minRssi"] = min_rssi

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        mac = d.pop("mac", UNSET)

        def _parse_min_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_rssi = _parse_min_rssi(d.pop("minRssi", UNSET))

        link_device_bluetooth_response_result = cls(
            dev_eui=dev_eui,
            mac=mac,
            min_rssi=min_rssi,
        )

        link_device_bluetooth_response_result.additional_properties = d
        return link_device_bluetooth_response_result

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
