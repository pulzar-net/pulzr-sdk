from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.list_device_configs_response_schemas_additional_property_type_0 import (
        ListDeviceConfigsResponseSchemasAdditionalPropertyType0,
    )


T = TypeVar("T", bound="ListDeviceConfigsResponseSchemas")


@_attrs_define
class ListDeviceConfigsResponseSchemas:
    additional_properties: dict[
        str, ListDeviceConfigsResponseSchemasAdditionalPropertyType0 | None
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_device_configs_response_schemas_additional_property_type_0 import (
            ListDeviceConfigsResponseSchemasAdditionalPropertyType0,  # noqa: PLC0415
        )

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(
                prop, ListDeviceConfigsResponseSchemasAdditionalPropertyType0
            ):
                field_dict[prop_name] = prop.to_dict()
            else:
                field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_device_configs_response_schemas_additional_property_type_0 import (
            ListDeviceConfigsResponseSchemasAdditionalPropertyType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        list_device_configs_response_schemas = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(
                data: object,
            ) -> ListDeviceConfigsResponseSchemasAdditionalPropertyType0 | None:
                if data is None:
                    return data
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    additional_property_type_0 = ListDeviceConfigsResponseSchemasAdditionalPropertyType0.from_dict(
                        data
                    )

                    return additional_property_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                return cast(
                    ListDeviceConfigsResponseSchemasAdditionalPropertyType0 | None, data
                )

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        list_device_configs_response_schemas.additional_properties = (
            additional_properties
        )
        return list_device_configs_response_schemas

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> ListDeviceConfigsResponseSchemasAdditionalPropertyType0 | None:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: ListDeviceConfigsResponseSchemasAdditionalPropertyType0 | None,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
