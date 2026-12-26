from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceCommandParam")


@_attrs_define
class DeviceCommandParam:
    """
    Attributes:
        name (str):
        min_ (int):
        max_ (int):
        title (str | Unset):
        unit (str | Unset):
        default (int | Unset):
        optional (bool | Unset): Bluetooth commands only.
    """

    name: str
    min_: int
    max_: int
    title: str | Unset = UNSET
    unit: str | Unset = UNSET
    default: int | Unset = UNSET
    optional: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        min_ = self.min_

        max_ = self.max_

        title = self.title

        unit = self.unit

        default = self.default

        optional = self.optional

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "min": min_,
                "max": max_,
            }
        )
        if title is not UNSET:
            field_dict["title"] = title
        if unit is not UNSET:
            field_dict["unit"] = unit
        if default is not UNSET:
            field_dict["default"] = default
        if optional is not UNSET:
            field_dict["optional"] = optional

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        min_ = d.pop("min")

        max_ = d.pop("max")

        title = d.pop("title", UNSET)

        unit = d.pop("unit", UNSET)

        default = d.pop("default", UNSET)

        optional = d.pop("optional", UNSET)

        device_command_param = cls(
            name=name,
            min_=min_,
            max_=max_,
            title=title,
            unit=unit,
            default=default,
            optional=optional,
        )

        device_command_param.additional_properties = d
        return device_command_param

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
