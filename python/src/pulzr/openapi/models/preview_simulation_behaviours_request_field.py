from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.preview_simulation_behaviours_request_field_type import (
    PreviewSimulationBehavioursRequestFieldType,
    check_preview_simulation_behaviours_request_field_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PreviewSimulationBehavioursRequestField")


@_attrs_define
class PreviewSimulationBehavioursRequestField:
    """
    Attributes:
        field (str):
        quantity (str | Unset): From GET /api/v1/quantities
        unit (str | Unset):
        type_ (PreviewSimulationBehavioursRequestFieldType | Unset):
        description (str | Unset):
    """

    field: str
    quantity: str | Unset = UNSET
    unit: str | Unset = UNSET
    type_: PreviewSimulationBehavioursRequestFieldType | Unset = UNSET
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        quantity = self.quantity

        unit = self.unit

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
            }
        )
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit is not UNSET:
            field_dict["unit"] = unit
        if type_ is not UNSET:
            field_dict["type"] = type_
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = d.pop("field")

        quantity = d.pop("quantity", UNSET)

        unit = d.pop("unit", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: PreviewSimulationBehavioursRequestFieldType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_preview_simulation_behaviours_request_field_type(_type_)

        description = d.pop("description", UNSET)

        preview_simulation_behaviours_request_field = cls(
            field=field,
            quantity=quantity,
            unit=unit,
            type_=type_,
            description=description,
        )

        preview_simulation_behaviours_request_field.additional_properties = d
        return preview_simulation_behaviours_request_field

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
