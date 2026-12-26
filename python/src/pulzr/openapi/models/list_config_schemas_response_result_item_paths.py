from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_config_schemas_response_result_item_paths_additional_property_item import (
    ListConfigSchemasResponseResultItemPathsAdditionalPropertyItem,
    check_list_config_schemas_response_result_item_paths_additional_property_item,
)

T = TypeVar("T", bound="ListConfigSchemasResponseResultItemPaths")


@_attrs_define
class ListConfigSchemasResponseResultItemPaths:
    additional_properties: dict[
        str, list[ListConfigSchemasResponseResultItemPathsAdditionalPropertyItem]
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = []
            for additional_property_item_data in prop:
                additional_property_item: str = additional_property_item_data
                field_dict[prop_name].append(additional_property_item)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        list_config_schemas_response_result_item_paths = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = []
            _additional_property = prop_dict
            for additional_property_item_data in _additional_property:
                additional_property_item = check_list_config_schemas_response_result_item_paths_additional_property_item(
                    additional_property_item_data
                )

                additional_property.append(additional_property_item)

            additional_properties[prop_name] = additional_property

        list_config_schemas_response_result_item_paths.additional_properties = (
            additional_properties
        )
        return list_config_schemas_response_result_item_paths

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> list[ListConfigSchemasResponseResultItemPathsAdditionalPropertyItem]:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: list[ListConfigSchemasResponseResultItemPathsAdditionalPropertyItem],
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
