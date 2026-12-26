from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.run_sql_response_column import RunSqlResponseColumn


T = TypeVar("T", bound="RunSqlResponse")


@_attrs_define
class RunSqlResponse:
    """
    Attributes:
        columns (list[RunSqlResponseColumn] | Unset):
        rows (list[list[Any]] | Unset):
        row_count (int | Unset):
        truncated (bool | Unset):
        elapsed_ms (int | Unset):
    """

    columns: list[RunSqlResponseColumn] | Unset = UNSET
    rows: list[list[Any]] | Unset = UNSET
    row_count: int | Unset = UNSET
    truncated: bool | Unset = UNSET
    elapsed_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        columns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.columns, Unset):
            columns = []
            for columns_item_data in self.columns:
                columns_item = columns_item_data.to_dict()
                columns.append(columns_item)

        rows: list[list[Any]] | Unset = UNSET
        if not isinstance(self.rows, Unset):
            rows = []
            for rows_item_data in self.rows:
                rows_item = rows_item_data

                rows.append(rows_item)

        row_count = self.row_count

        truncated = self.truncated

        elapsed_ms = self.elapsed_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if columns is not UNSET:
            field_dict["columns"] = columns
        if rows is not UNSET:
            field_dict["rows"] = rows
        if row_count is not UNSET:
            field_dict["rowCount"] = row_count
        if truncated is not UNSET:
            field_dict["truncated"] = truncated
        if elapsed_ms is not UNSET:
            field_dict["elapsedMs"] = elapsed_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_sql_response_column import RunSqlResponseColumn  # noqa: PLC0415

        d = dict(src_dict)
        _columns = d.pop("columns", UNSET)
        columns: list[RunSqlResponseColumn] | Unset = UNSET
        if _columns is not UNSET:
            columns = []
            for columns_item_data in _columns:
                columns_item = RunSqlResponseColumn.from_dict(columns_item_data)

                columns.append(columns_item)

        _rows = d.pop("rows", UNSET)
        rows: list[list[Any]] | Unset = UNSET
        if _rows is not UNSET:
            rows = []
            for rows_item_data in _rows:
                rows_item = cast(list[Any], rows_item_data)

                rows.append(rows_item)

        row_count = d.pop("rowCount", UNSET)

        truncated = d.pop("truncated", UNSET)

        elapsed_ms = d.pop("elapsedMs", UNSET)

        run_sql_response = cls(
            columns=columns,
            rows=rows,
            row_count=row_count,
            truncated=truncated,
            elapsed_ms=elapsed_ms,
        )

        run_sql_response.additional_properties = d
        return run_sql_response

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
