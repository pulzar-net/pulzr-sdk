from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetDeviceStreamQuery")


@_attrs_define
class GetDeviceStreamQuery:
    """
    Attributes:
        after (int | Unset):  Default: -1.
        limit (int | Unset):  Default: 100.
        frames (bool | Unset):  Default: True.
    """

    after: int | Unset = -1
    limit: int | Unset = 100
    frames: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        after = self.after

        limit = self.limit

        frames = self.frames

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if after is not UNSET:
            field_dict["after"] = after
        if limit is not UNSET:
            field_dict["limit"] = limit
        if frames is not UNSET:
            field_dict["frames"] = frames

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        after = d.pop("after", UNSET)

        limit = d.pop("limit", UNSET)

        frames = d.pop("frames", UNSET)

        get_device_stream_query = cls(
            after=after,
            limit=limit,
            frames=frames,
        )

        get_device_stream_query.additional_properties = d
        return get_device_stream_query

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
