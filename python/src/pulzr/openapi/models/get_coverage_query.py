from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_coverage_query_resolution import (
    GetCoverageQueryResolution,
    check_get_coverage_query_resolution,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetCoverageQuery")


@_attrs_define
class GetCoverageQuery:
    """
    Attributes:
        gateway_id (str | Unset):
        resolution (GetCoverageQueryResolution | Unset): H3 resolution. 9 is about 0.1 km² per cell; each step coarser
            is about seven times larger. Default: 9.
        bbox (str | Unset): west,south,east,north in degrees.
    """

    gateway_id: str | Unset = UNSET
    resolution: GetCoverageQueryResolution | Unset = 9
    bbox: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        resolution: int | Unset = UNSET
        if not isinstance(self.resolution, Unset):
            resolution = self.resolution

        bbox = self.bbox

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if resolution is not UNSET:
            field_dict["resolution"] = resolution
        if bbox is not UNSET:
            field_dict["bbox"] = bbox

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        _resolution = d.pop("resolution", UNSET)
        resolution: GetCoverageQueryResolution | Unset
        if isinstance(_resolution, Unset):
            resolution = UNSET
        else:
            resolution = check_get_coverage_query_resolution(_resolution)

        bbox = d.pop("bbox", UNSET)

        get_coverage_query = cls(
            gateway_id=gateway_id,
            resolution=resolution,
            bbox=bbox,
        )

        get_coverage_query.additional_properties = d
        return get_coverage_query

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
