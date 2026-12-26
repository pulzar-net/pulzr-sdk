from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BusRetention")


@_attrs_define
class BusRetention:
    """
    Attributes:
        adapter (str | Unset):
        retention_hours (int | None | Unset):
        org_hours (int | Unset):
    """

    adapter: str | Unset = UNSET
    retention_hours: int | None | Unset = UNSET
    org_hours: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        adapter = self.adapter

        retention_hours: int | None | Unset
        if isinstance(self.retention_hours, Unset):
            retention_hours = UNSET
        else:
            retention_hours = self.retention_hours

        org_hours = self.org_hours

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if adapter is not UNSET:
            field_dict["adapter"] = adapter
        if retention_hours is not UNSET:
            field_dict["retentionHours"] = retention_hours
        if org_hours is not UNSET:
            field_dict["orgHours"] = org_hours

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        adapter = d.pop("adapter", UNSET)

        def _parse_retention_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retention_hours = _parse_retention_hours(d.pop("retentionHours", UNSET))

        org_hours = d.pop("orgHours", UNSET)

        bus_retention = cls(
            adapter=adapter,
            retention_hours=retention_hours,
            org_hours=org_hours,
        )

        bus_retention.additional_properties = d
        return bus_retention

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
