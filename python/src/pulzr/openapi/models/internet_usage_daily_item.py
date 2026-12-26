from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InternetUsageDailyItem")


@_attrs_define
class InternetUsageDailyItem:
    """
    Attributes:
        day (datetime.date | Unset):
        internet_bytes (int | Unset):
        cellular_bytes (int | Unset):
    """

    day: datetime.date | Unset = UNSET
    internet_bytes: int | Unset = UNSET
    cellular_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        day: str | Unset = UNSET
        if not isinstance(self.day, Unset):
            day = self.day.isoformat()

        internet_bytes = self.internet_bytes

        cellular_bytes = self.cellular_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if day is not UNSET:
            field_dict["day"] = day
        if internet_bytes is not UNSET:
            field_dict["internetBytes"] = internet_bytes
        if cellular_bytes is not UNSET:
            field_dict["cellularBytes"] = cellular_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _day = d.pop("day", UNSET)
        day: datetime.date | Unset
        if isinstance(_day, Unset):
            day = UNSET
        else:
            day = datetime.date.fromisoformat(_day)

        internet_bytes = d.pop("internetBytes", UNSET)

        cellular_bytes = d.pop("cellularBytes", UNSET)

        internet_usage_daily_item = cls(
            day=day,
            internet_bytes=internet_bytes,
            cellular_bytes=cellular_bytes,
        )

        internet_usage_daily_item.additional_properties = d
        return internet_usage_daily_item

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
