from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LinkDeviceBluetoothRequest")


@_attrs_define
class LinkDeviceBluetoothRequest:
    """
    Attributes:
        mac (str):
        min_rssi (int | Unset):
    """

    mac: str
    min_rssi: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mac = self.mac

        min_rssi = self.min_rssi

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mac": mac,
            }
        )
        if min_rssi is not UNSET:
            field_dict["minRssi"] = min_rssi

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mac = d.pop("mac")

        min_rssi = d.pop("minRssi", UNSET)

        link_device_bluetooth_request = cls(
            mac=mac,
            min_rssi=min_rssi,
        )

        link_device_bluetooth_request.additional_properties = d
        return link_device_bluetooth_request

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
