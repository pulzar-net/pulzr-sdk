from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceRetention")


@_attrs_define
class DeviceRetention:
    """
    Attributes:
        hours (int | None | Unset): The device's own setting.
        adapter_hours (int | None | Unset): Its adapter's, for a unit behind a gateway or IP device.
        effective_hours (int | None | Unset): What is kept to; null is the organization's retention.
        org_hours (int | Unset):
    """

    hours: int | None | Unset = UNSET
    adapter_hours: int | None | Unset = UNSET
    effective_hours: int | None | Unset = UNSET
    org_hours: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hours: int | None | Unset
        if isinstance(self.hours, Unset):
            hours = UNSET
        else:
            hours = self.hours

        adapter_hours: int | None | Unset
        if isinstance(self.adapter_hours, Unset):
            adapter_hours = UNSET
        else:
            adapter_hours = self.adapter_hours

        effective_hours: int | None | Unset
        if isinstance(self.effective_hours, Unset):
            effective_hours = UNSET
        else:
            effective_hours = self.effective_hours

        org_hours = self.org_hours

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hours is not UNSET:
            field_dict["hours"] = hours
        if adapter_hours is not UNSET:
            field_dict["adapterHours"] = adapter_hours
        if effective_hours is not UNSET:
            field_dict["effectiveHours"] = effective_hours
        if org_hours is not UNSET:
            field_dict["orgHours"] = org_hours

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        hours = _parse_hours(d.pop("hours", UNSET))

        def _parse_adapter_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        adapter_hours = _parse_adapter_hours(d.pop("adapterHours", UNSET))

        def _parse_effective_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        effective_hours = _parse_effective_hours(d.pop("effectiveHours", UNSET))

        org_hours = d.pop("orgHours", UNSET)

        device_retention = cls(
            hours=hours,
            adapter_hours=adapter_hours,
            effective_hours=effective_hours,
            org_hours=org_hours,
        )

        device_retention.additional_properties = d
        return device_retention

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
