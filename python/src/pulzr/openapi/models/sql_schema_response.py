from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sql_schema_response_org import SqlSchemaResponseOrg
    from ..models.sql_schema_response_table import SqlSchemaResponseTable


T = TypeVar("T", bound="SqlSchemaResponse")


@_attrs_define
class SqlSchemaResponse:
    """
    Attributes:
        tables (list[SqlSchemaResponseTable] | Unset):
        orgs (list[SqlSchemaResponseOrg] | Unset): The organizations whose rows the tables hold, this one first.
    """

    tables: list[SqlSchemaResponseTable] | Unset = UNSET
    orgs: list[SqlSchemaResponseOrg] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tables: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tables, Unset):
            tables = []
            for tables_item_data in self.tables:
                tables_item = tables_item_data.to_dict()
                tables.append(tables_item)

        orgs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.orgs, Unset):
            orgs = []
            for orgs_item_data in self.orgs:
                orgs_item = orgs_item_data.to_dict()
                orgs.append(orgs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tables is not UNSET:
            field_dict["tables"] = tables
        if orgs is not UNSET:
            field_dict["orgs"] = orgs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sql_schema_response_org import SqlSchemaResponseOrg  # noqa: PLC0415
        from ..models.sql_schema_response_table import SqlSchemaResponseTable  # noqa: PLC0415

        d = dict(src_dict)
        _tables = d.pop("tables", UNSET)
        tables: list[SqlSchemaResponseTable] | Unset = UNSET
        if _tables is not UNSET:
            tables = []
            for tables_item_data in _tables:
                tables_item = SqlSchemaResponseTable.from_dict(tables_item_data)

                tables.append(tables_item)

        _orgs = d.pop("orgs", UNSET)
        orgs: list[SqlSchemaResponseOrg] | Unset = UNSET
        if _orgs is not UNSET:
            orgs = []
            for orgs_item_data in _orgs:
                orgs_item = SqlSchemaResponseOrg.from_dict(orgs_item_data)

                orgs.append(orgs_item)

        sql_schema_response = cls(
            tables=tables,
            orgs=orgs,
        )

        sql_schema_response.additional_properties = d
        return sql_schema_response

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
