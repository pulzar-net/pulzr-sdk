from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_public_coverage_query_resolution import (
    GetPublicCoverageQueryResolution,
    check_get_public_coverage_query_resolution,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPublicCoverageQuery")


@_attrs_define
class GetPublicCoverageQuery:
    """
    Attributes:
        bbox (str): west,south,east,north in degrees, at most 2 degrees each way and 1 square degree in all.
        resolution (GetPublicCoverageQueryResolution | Unset):  Default: 8.
    """

    bbox: str
    resolution: GetPublicCoverageQueryResolution | Unset = 8
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bbox = self.bbox

        resolution: int | Unset = UNSET
        if not isinstance(self.resolution, Unset):
            resolution = self.resolution

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bbox": bbox,
            }
        )
        if resolution is not UNSET:
            field_dict["resolution"] = resolution

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bbox = d.pop("bbox")

        _resolution = d.pop("resolution", UNSET)
        resolution: GetPublicCoverageQueryResolution | Unset
        if isinstance(_resolution, Unset):
            resolution = UNSET
        else:
            resolution = check_get_public_coverage_query_resolution(_resolution)

        get_public_coverage_query = cls(
            bbox=bbox,
            resolution=resolution,
        )

        get_public_coverage_query.additional_properties = d
        return get_public_coverage_query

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
