from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sql_schema_response_table_column import SqlSchemaResponseTableColumn


T = TypeVar("T", bound="SqlSchemaResponseTable")


@_attrs_define
class SqlSchemaResponseTable:
    """
    Attributes:
        name (str | Unset):
        description (str | Unset):
        columns (list[SqlSchemaResponseTableColumn] | Unset):
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    columns: list[SqlSchemaResponseTableColumn] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        columns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.columns, Unset):
            columns = []
            for columns_item_data in self.columns:
                columns_item = columns_item_data.to_dict()
                columns.append(columns_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if columns is not UNSET:
            field_dict["columns"] = columns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sql_schema_response_table_column import (
            SqlSchemaResponseTableColumn,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _columns = d.pop("columns", UNSET)
        columns: list[SqlSchemaResponseTableColumn] | Unset = UNSET
        if _columns is not UNSET:
            columns = []
            for columns_item_data in _columns:
                columns_item = SqlSchemaResponseTableColumn.from_dict(columns_item_data)

                columns.append(columns_item)

        sql_schema_response_table = cls(
            name=name,
            description=description,
            columns=columns,
        )

        sql_schema_response_table.additional_properties = d
        return sql_schema_response_table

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
