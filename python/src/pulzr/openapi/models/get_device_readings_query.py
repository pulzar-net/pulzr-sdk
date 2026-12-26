from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_device_readings_query_from import (
    GetDeviceReadingsQueryFrom,
    check_get_device_readings_query_from,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetDeviceReadingsQuery")


@_attrs_define
class GetDeviceReadingsQuery:
    """
    Attributes:
        from_ (GetDeviceReadingsQueryFrom | Unset): The window, ending now. `since` is accepted as an alias. Default:
            'now-24h'.
        limit (int | Unset): Uplinks. Default: 100.
    """

    from_: GetDeviceReadingsQueryFrom | Unset = "now-24h"
    limit: int | Unset = 100
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _from_ = d.pop("from", UNSET)
        from_: GetDeviceReadingsQueryFrom | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = check_get_device_readings_query_from(_from_)

        limit = d.pop("limit", UNSET)

        get_device_readings_query = cls(
            from_=from_,
            limit=limit,
        )

        get_device_readings_query.additional_properties = d
        return get_device_readings_query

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
