from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="FieldValueName")


@_attrs_define
class FieldValueName:
    """
    Attributes:
        value (bool | float):
        label (str):
        color (str | Unset): success, warning, error, info, primary or neutral (the theme's, so light and dark both
            read), or a hex color.
    """

    value: bool | float
    label: str
    color: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value: bool | float
        value = self.value

        label = self.label

        color = self.color

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "label": label,
            }
        )
        if color is not UNSET:
            field_dict["color"] = color

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_value(data: object) -> bool | float:
            return cast(bool | float, data)

        value = _parse_value(d.pop("value"))

        label = d.pop("label")

        color = d.pop("color", UNSET)

        field_value_name = cls(
            value=value,
            label=label,
            color=color,
        )

        return field_value_name
