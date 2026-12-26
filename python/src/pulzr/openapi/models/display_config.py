from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.display_config_fields import DisplayConfigFields


T = TypeVar("T", bound="DisplayConfig")


@_attrs_define
class DisplayConfig:
    """How a device page draws the fields. Nothing here changes a value.

    Attributes:
        fields (DisplayConfigFields | Unset):
    """

    fields: DisplayConfigFields | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = self.fields.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.display_config_fields import DisplayConfigFields  # noqa: PLC0415

        d = dict(src_dict)
        _fields = d.pop("fields", UNSET)
        fields: DisplayConfigFields | Unset
        if isinstance(_fields, Unset):
            fields = UNSET
        else:
            fields = DisplayConfigFields.from_dict(_fields)

        display_config = cls(
            fields=fields,
        )

        return display_config
