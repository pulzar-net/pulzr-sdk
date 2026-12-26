from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.value_aliases_value_aliases_additional_property import (
        ValueAliasesValueAliasesAdditionalProperty,
    )


T = TypeVar("T", bound="ValueAliases")


@_attrs_define
class ValueAliases:
    """Text values the type's codec has renamed, `{field: {former: current}}`. Filters, Explore rows, traffic breakdowns
    and agent triggers treat a former value as the current one, so a condition on either spelling matches uplinks stored
    with either.

    """

    additional_properties: dict[str, ValueAliasesValueAliasesAdditionalProperty] = (
        _attrs_field(init=False, factory=dict)
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.value_aliases_value_aliases_additional_property import (
            ValueAliasesValueAliasesAdditionalProperty,  # noqa: PLC0415
        )

        d = dict(src_dict)
        value_aliases = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ValueAliasesValueAliasesAdditionalProperty.from_dict(
                prop_dict
            )

            additional_properties[prop_name] = additional_property

        value_aliases.additional_properties = additional_properties
        return value_aliases

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ValueAliasesValueAliasesAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: ValueAliasesValueAliasesAdditionalProperty
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
