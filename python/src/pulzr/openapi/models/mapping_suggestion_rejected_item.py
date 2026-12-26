from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.field_mapping import FieldMapping


T = TypeVar("T", bound="MappingSuggestionRejectedItem")


@_attrs_define
class MappingSuggestionRejectedItem:
    """
    Attributes:
        field (str):
        error (str):
        mapping (FieldMapping | Unset):
    """

    field: str
    error: str
    mapping: FieldMapping | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        error = self.error

        mapping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mapping, Unset):
            mapping = self.mapping.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
                "error": error,
            }
        )
        if mapping is not UNSET:
            field_dict["mapping"] = mapping

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.field_mapping import FieldMapping  # noqa: PLC0415

        d = dict(src_dict)
        field = d.pop("field")

        error = d.pop("error")

        _mapping = d.pop("mapping", UNSET)
        mapping: FieldMapping | Unset
        if isinstance(_mapping, Unset):
            mapping = UNSET
        else:
            mapping = FieldMapping.from_dict(_mapping)

        mapping_suggestion_rejected_item = cls(
            field=field,
            error=error,
            mapping=mapping,
        )

        mapping_suggestion_rejected_item.additional_properties = d
        return mapping_suggestion_rejected_item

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
