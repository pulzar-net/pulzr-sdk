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
    from ..models.coverage_collection_feature_geometry import (
        CoverageCollectionFeatureGeometry,
    )
    from ..models.coverage_collection_feature_properties import (
        CoverageCollectionFeatureProperties,
    )


T = TypeVar("T", bound="CoverageCollectionFeature")


@_attrs_define
class CoverageCollectionFeature:
    """
    Attributes:
        type_ (Literal['Feature'] | Unset):
        id (str | Unset): The H3 cell.
        geometry (CoverageCollectionFeatureGeometry | Unset):
        properties (CoverageCollectionFeatureProperties | Unset):
    """

    type_: Literal["Feature"] | Unset = UNSET
    id: str | Unset = UNSET
    geometry: CoverageCollectionFeatureGeometry | Unset = UNSET
    properties: CoverageCollectionFeatureProperties | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        id = self.id

        geometry: dict[str, Any] | Unset = UNSET
        if not isinstance(self.geometry, Unset):
            geometry = self.geometry.to_dict()

        properties: dict[str, Any] | Unset = UNSET
        if not isinstance(self.properties, Unset):
            properties = self.properties.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if id is not UNSET:
            field_dict["id"] = id
        if geometry is not UNSET:
            field_dict["geometry"] = geometry
        if properties is not UNSET:
            field_dict["properties"] = properties

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coverage_collection_feature_geometry import (
            CoverageCollectionFeatureGeometry,  # noqa: PLC0415
        )
        from ..models.coverage_collection_feature_properties import (
            CoverageCollectionFeatureProperties,  # noqa: PLC0415
        )

        d = dict(src_dict)
        type_ = cast(Literal["Feature"] | Unset, d.pop("type", UNSET))
        if type_ != "Feature" and not isinstance(type_, Unset):
            raise ValueError(f"type must match const 'Feature', got '{type_}'")

        id = d.pop("id", UNSET)

        _geometry = d.pop("geometry", UNSET)
        geometry: CoverageCollectionFeatureGeometry | Unset
        if isinstance(_geometry, Unset):
            geometry = UNSET
        else:
            geometry = CoverageCollectionFeatureGeometry.from_dict(_geometry)

        _properties = d.pop("properties", UNSET)
        properties: CoverageCollectionFeatureProperties | Unset
        if isinstance(_properties, Unset):
            properties = UNSET
        else:
            properties = CoverageCollectionFeatureProperties.from_dict(_properties)

        coverage_collection_feature = cls(
            type_=type_,
            id=id,
            geometry=geometry,
            properties=properties,
        )

        coverage_collection_feature.additional_properties = d
        return coverage_collection_feature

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
