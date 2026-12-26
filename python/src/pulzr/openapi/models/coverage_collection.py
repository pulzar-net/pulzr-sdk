from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coverage_collection_feature import CoverageCollectionFeature


T = TypeVar("T", bound="CoverageCollection")


@_attrs_define
class CoverageCollection:
    """A GeoJSON FeatureCollection of H3 cells.

    Attributes:
        type_ (Literal['FeatureCollection'] | Unset):
        resolution (int | Unset):
        truncated (bool | Unset): True when more than 5000 cells matched; narrow the bbox or coarsen.
        features (list[CoverageCollectionFeature] | Unset):
    """

    type_: Literal["FeatureCollection"] | Unset = UNSET
    resolution: int | Unset = UNSET
    truncated: bool | Unset = UNSET
    features: list[CoverageCollectionFeature] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        resolution = self.resolution

        truncated = self.truncated

        features: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = []
            for features_item_data in self.features:
                features_item = features_item_data.to_dict()
                features.append(features_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if resolution is not UNSET:
            field_dict["resolution"] = resolution
        if truncated is not UNSET:
            field_dict["truncated"] = truncated
        if features is not UNSET:
            field_dict["features"] = features

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coverage_collection_feature import CoverageCollectionFeature  # noqa: PLC0415

        d = dict(src_dict)
        type_ = cast(Literal["FeatureCollection"] | Unset, d.pop("type", UNSET))
        if type_ != "FeatureCollection" and not isinstance(type_, Unset):
            raise ValueError(
                f"type must match const 'FeatureCollection', got '{type_}'"
            )

        resolution = d.pop("resolution", UNSET)

        truncated = d.pop("truncated", UNSET)

        _features = d.pop("features", UNSET)
        features: list[CoverageCollectionFeature] | Unset = UNSET
        if _features is not UNSET:
            features = []
            for features_item_data in _features:
                features_item = CoverageCollectionFeature.from_dict(features_item_data)

                features.append(features_item)

        coverage_collection = cls(
            type_=type_,
            resolution=resolution,
            truncated=truncated,
            features=features,
        )

        coverage_collection.additional_properties = d
        return coverage_collection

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
