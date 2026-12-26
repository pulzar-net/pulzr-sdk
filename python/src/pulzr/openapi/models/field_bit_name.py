from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="FieldBitName")


@_attrs_define
class FieldBitName:
    """
    Attributes:
        bit (int):
        label (str):
        color (str | Unset): success, warning, error, info, primary or neutral (the theme's, so light and dark both
            read), or a hex color.
    """

    bit: int
    label: str
    color: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        bit = self.bit

        label = self.label

        color = self.color

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "bit": bit,
                "label": label,
            }
        )
        if color is not UNSET:
            field_dict["color"] = color

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bit = d.pop("bit")

        label = d.pop("label")

        color = d.pop("color", UNSET)

        field_bit_name = cls(
            bit=bit,
            label=label,
            color=color,
        )

        return field_bit_name
