from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetSimUsageResponseResultItem")


@_attrs_define
class GetSimUsageResponseResultItem:
    """
    Attributes:
        day (datetime.date | Unset):
        remaining_mb (float | Unset):
        used_mb (float | None | Unset):
        topped_up_mb (float | None | Unset):
        sims (int | Unset):
        not_enabled (int | Unset):
    """

    day: datetime.date | Unset = UNSET
    remaining_mb: float | Unset = UNSET
    used_mb: float | None | Unset = UNSET
    topped_up_mb: float | None | Unset = UNSET
    sims: int | Unset = UNSET
    not_enabled: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        day: str | Unset = UNSET
        if not isinstance(self.day, Unset):
            day = self.day.isoformat()

        remaining_mb = self.remaining_mb

        used_mb: float | None | Unset
        if isinstance(self.used_mb, Unset):
            used_mb = UNSET
        else:
            used_mb = self.used_mb

        topped_up_mb: float | None | Unset
        if isinstance(self.topped_up_mb, Unset):
            topped_up_mb = UNSET
        else:
            topped_up_mb = self.topped_up_mb

        sims = self.sims

        not_enabled = self.not_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if day is not UNSET:
            field_dict["day"] = day
        if remaining_mb is not UNSET:
            field_dict["remainingMb"] = remaining_mb
        if used_mb is not UNSET:
            field_dict["usedMb"] = used_mb
        if topped_up_mb is not UNSET:
            field_dict["toppedUpMb"] = topped_up_mb
        if sims is not UNSET:
            field_dict["sims"] = sims
        if not_enabled is not UNSET:
            field_dict["notEnabled"] = not_enabled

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

        remaining_mb = d.pop("remainingMb", UNSET)

        def _parse_used_mb(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        used_mb = _parse_used_mb(d.pop("usedMb", UNSET))

        def _parse_topped_up_mb(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        topped_up_mb = _parse_topped_up_mb(d.pop("toppedUpMb", UNSET))

        sims = d.pop("sims", UNSET)

        not_enabled = d.pop("notEnabled", UNSET)

        get_sim_usage_response_result_item = cls(
            day=day,
            remaining_mb=remaining_mb,
            used_mb=used_mb,
            topped_up_mb=topped_up_mb,
            sims=sims,
            not_enabled=not_enabled,
        )

        get_sim_usage_response_result_item.additional_properties = d
        return get_sim_usage_response_result_item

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
