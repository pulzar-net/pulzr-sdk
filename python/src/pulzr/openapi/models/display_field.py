from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.display_field_show import DisplayFieldShow, check_display_field_show
from ..types import UNSET, Unset

T = TypeVar("T", bound="DisplayField")


@_attrs_define
class DisplayField:
    """
    Attributes:
        show (DisplayFieldShow | Unset):
        label (str | Unset):
        invert (bool | Unset):
        favorite (bool | Unset):
    """

    show: DisplayFieldShow | Unset = UNSET
    label: str | Unset = UNSET
    invert: bool | Unset = UNSET
    favorite: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        show: str | Unset = UNSET
        if not isinstance(self.show, Unset):
            show = self.show

        label = self.label

        invert = self.invert

        favorite = self.favorite

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if show is not UNSET:
            field_dict["show"] = show
        if label is not UNSET:
            field_dict["label"] = label
        if invert is not UNSET:
            field_dict["invert"] = invert
        if favorite is not UNSET:
            field_dict["favorite"] = favorite

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _show = d.pop("show", UNSET)
        show: DisplayFieldShow | Unset
        if isinstance(_show, Unset):
            show = UNSET
        else:
            show = check_display_field_show(_show)

        label = d.pop("label", UNSET)

        invert = d.pop("invert", UNSET)

        favorite = d.pop("favorite", UNSET)

        display_field = cls(
            show=show,
            label=label,
            invert=invert,
            favorite=favorite,
        )

        return display_field
