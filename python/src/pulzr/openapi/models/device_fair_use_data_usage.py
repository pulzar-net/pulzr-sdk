from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeviceFairUseDataUsage")


@_attrs_define
class DeviceFairUseDataUsage:
    """
    Attributes:
        uplinks (int):
        uplink_airtime_ms (int):
        downlinks (int):
    """

    uplinks: int
    uplink_airtime_ms: int
    downlinks: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uplinks = self.uplinks

        uplink_airtime_ms = self.uplink_airtime_ms

        downlinks = self.downlinks

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uplinks": uplinks,
                "uplinkAirtimeMs": uplink_airtime_ms,
                "downlinks": downlinks,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uplinks = d.pop("uplinks")

        uplink_airtime_ms = d.pop("uplinkAirtimeMs")

        downlinks = d.pop("downlinks")

        device_fair_use_data_usage = cls(
            uplinks=uplinks,
            uplink_airtime_ms=uplink_airtime_ms,
            downlinks=downlinks,
        )

        device_fair_use_data_usage.additional_properties = d
        return device_fair_use_data_usage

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
