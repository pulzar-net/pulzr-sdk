from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_config_schemas_response_result_item_transport import (
    ListConfigSchemasResponseResultItemTransport,
    check_list_config_schemas_response_result_item_transport,
)

if TYPE_CHECKING:
    from ..models.list_config_schemas_response_result_item_ble_config_type_0 import (
        ListConfigSchemasResponseResultItemBleConfigType0,
    )
    from ..models.list_config_schemas_response_result_item_downlinks import (
        ListConfigSchemasResponseResultItemDownlinks,
    )
    from ..models.list_config_schemas_response_result_item_paths import (
        ListConfigSchemasResponseResultItemPaths,
    )
    from ..models.list_config_schemas_response_result_item_schema import (
        ListConfigSchemasResponseResultItemSchema,
    )


T = TypeVar("T", bound="ListConfigSchemasResponseResultItem")


@_attrs_define
class ListConfigSchemasResponseResultItem:
    """
    Attributes:
        id (str):
        name (str):
        transport (ListConfigSchemasResponseResultItemTransport):
        schema (ListConfigSchemasResponseResultItemSchema):
        paths (ListConfigSchemasResponseResultItemPaths):
        downlinks (ListConfigSchemasResponseResultItemDownlinks):
        ble_config (ListConfigSchemasResponseResultItemBleConfigType0 | None):
    """

    id: str
    name: str
    transport: ListConfigSchemasResponseResultItemTransport
    schema: ListConfigSchemasResponseResultItemSchema
    paths: ListConfigSchemasResponseResultItemPaths
    downlinks: ListConfigSchemasResponseResultItemDownlinks
    ble_config: ListConfigSchemasResponseResultItemBleConfigType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_config_schemas_response_result_item_ble_config_type_0 import (
            ListConfigSchemasResponseResultItemBleConfigType0,  # noqa: PLC0415
        )

        id = self.id

        name = self.name

        transport: str = self.transport

        schema = self.schema.to_dict()

        paths = self.paths.to_dict()

        downlinks = self.downlinks.to_dict()

        ble_config: dict[str, Any] | None
        if isinstance(
            self.ble_config, ListConfigSchemasResponseResultItemBleConfigType0
        ):
            ble_config = self.ble_config.to_dict()
        else:
            ble_config = self.ble_config

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "transport": transport,
                "schema": schema,
                "paths": paths,
                "downlinks": downlinks,
                "bleConfig": ble_config,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_config_schemas_response_result_item_ble_config_type_0 import (
            ListConfigSchemasResponseResultItemBleConfigType0,  # noqa: PLC0415
        )
        from ..models.list_config_schemas_response_result_item_downlinks import (
            ListConfigSchemasResponseResultItemDownlinks,  # noqa: PLC0415
        )
        from ..models.list_config_schemas_response_result_item_paths import (
            ListConfigSchemasResponseResultItemPaths,  # noqa: PLC0415
        )
        from ..models.list_config_schemas_response_result_item_schema import (
            ListConfigSchemasResponseResultItemSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        transport = check_list_config_schemas_response_result_item_transport(
            d.pop("transport")
        )

        schema = ListConfigSchemasResponseResultItemSchema.from_dict(d.pop("schema"))

        paths = ListConfigSchemasResponseResultItemPaths.from_dict(d.pop("paths"))

        downlinks = ListConfigSchemasResponseResultItemDownlinks.from_dict(
            d.pop("downlinks")
        )

        def _parse_ble_config(
            data: object,
        ) -> ListConfigSchemasResponseResultItemBleConfigType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ble_config_type_0 = (
                    ListConfigSchemasResponseResultItemBleConfigType0.from_dict(data)
                )

                return ble_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListConfigSchemasResponseResultItemBleConfigType0 | None, data)

        ble_config = _parse_ble_config(d.pop("bleConfig"))

        list_config_schemas_response_result_item = cls(
            id=id,
            name=name,
            transport=transport,
            schema=schema,
            paths=paths,
            downlinks=downlinks,
            ble_config=ble_config,
        )

        list_config_schemas_response_result_item.additional_properties = d
        return list_config_schemas_response_result_item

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
