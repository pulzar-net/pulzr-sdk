from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_fair_use_data_policy_mode import (
    DeviceFairUseDataPolicyMode,
    check_device_fair_use_data_policy_mode,
)

T = TypeVar("T", bound="DeviceFairUseDataPolicy")


@_attrs_define
class DeviceFairUseDataPolicy:
    """
    Attributes:
        uplink_airtime_seconds (int | None):
        downlinks (int | None):
        mode (DeviceFairUseDataPolicyMode):
    """

    uplink_airtime_seconds: int | None
    downlinks: int | None
    mode: DeviceFairUseDataPolicyMode
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uplink_airtime_seconds: int | None
        uplink_airtime_seconds = self.uplink_airtime_seconds

        downlinks: int | None
        downlinks = self.downlinks

        mode: str = self.mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uplinkAirtimeSeconds": uplink_airtime_seconds,
                "downlinks": downlinks,
                "mode": mode,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_uplink_airtime_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        uplink_airtime_seconds = _parse_uplink_airtime_seconds(
            d.pop("uplinkAirtimeSeconds")
        )

        def _parse_downlinks(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        downlinks = _parse_downlinks(d.pop("downlinks"))

        mode = check_device_fair_use_data_policy_mode(d.pop("mode"))

        device_fair_use_data_policy = cls(
            uplink_airtime_seconds=uplink_airtime_seconds,
            downlinks=downlinks,
            mode=mode,
        )

        device_fair_use_data_policy.additional_properties = d
        return device_fair_use_data_policy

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
