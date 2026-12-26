from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceProfileOptionOccupancy")


@_attrs_define
class DeviceProfileOptionOccupancy:
    """Which decoded field means occupied, and optionally the value that counts.

    Attributes:
        field (str | Unset):
        equals (Any | Unset):
    """

    field: str | Unset = UNSET
    equals: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        equals = self.equals

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field is not UNSET:
            field_dict["field"] = field
        if equals is not UNSET:
            field_dict["equals"] = equals

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = d.pop("field", UNSET)

        equals = d.pop("equals", UNSET)

        device_profile_option_occupancy = cls(
            field=field,
            equals=equals,
        )

        device_profile_option_occupancy.additional_properties = d
        return device_profile_option_occupancy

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
