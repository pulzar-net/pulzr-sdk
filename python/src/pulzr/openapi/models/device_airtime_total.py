from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceAirtimeTotal")


@_attrs_define
class DeviceAirtimeTotal:
    """
    Attributes:
        uplinks (int | Unset):
        uplink_airtime_ms (float | Unset):
        downlinks (int | Unset):
        downlink_airtime_ms (float | Unset):
    """

    uplinks: int | Unset = UNSET
    uplink_airtime_ms: float | Unset = UNSET
    downlinks: int | Unset = UNSET
    downlink_airtime_ms: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uplinks = self.uplinks

        uplink_airtime_ms = self.uplink_airtime_ms

        downlinks = self.downlinks

        downlink_airtime_ms = self.downlink_airtime_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uplinks is not UNSET:
            field_dict["uplinks"] = uplinks
        if uplink_airtime_ms is not UNSET:
            field_dict["uplinkAirtimeMs"] = uplink_airtime_ms
        if downlinks is not UNSET:
            field_dict["downlinks"] = downlinks
        if downlink_airtime_ms is not UNSET:
            field_dict["downlinkAirtimeMs"] = downlink_airtime_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uplinks = d.pop("uplinks", UNSET)

        uplink_airtime_ms = d.pop("uplinkAirtimeMs", UNSET)

        downlinks = d.pop("downlinks", UNSET)

        downlink_airtime_ms = d.pop("downlinkAirtimeMs", UNSET)

        device_airtime_total = cls(
            uplinks=uplinks,
            uplink_airtime_ms=uplink_airtime_ms,
            downlinks=downlinks,
            downlink_airtime_ms=downlink_airtime_ms,
        )

        device_airtime_total.additional_properties = d
        return device_airtime_total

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
