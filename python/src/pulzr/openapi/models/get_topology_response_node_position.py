from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_topology_response_node_position_source import (
    GetTopologyResponseNodePositionSource,
    check_get_topology_response_node_position_source,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetTopologyResponseNodePosition")


@_attrs_define
class GetTopologyResponseNodePosition:
    """
    Attributes:
        latitude (float | Unset):
        longitude (float | Unset):
        source (GetTopologyResponseNodePositionSource | Unset):
    """

    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    source: GetTopologyResponseNodePositionSource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        latitude = self.latitude

        longitude = self.longitude

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        _source = d.pop("source", UNSET)
        source: GetTopologyResponseNodePositionSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_get_topology_response_node_position_source(_source)

        get_topology_response_node_position = cls(
            latitude=latitude,
            longitude=longitude,
            source=source,
        )

        get_topology_response_node_position.additional_properties = d
        return get_topology_response_node_position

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
