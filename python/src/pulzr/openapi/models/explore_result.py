from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.explore_result_row import ExploreResultRow


T = TypeVar("T", bound="ExploreResult")


@_attrs_define
class ExploreResult:
    """
    Attributes:
        columns (list[str]): The first row's keys; empty when no rows.
        rows (list[ExploreResultRow]):
        row_count (int):
        truncated (bool):
        from_ (datetime.datetime):
        to (datetime.datetime):
    """

    columns: list[str]
    rows: list[ExploreResultRow]
    row_count: int
    truncated: bool
    from_: datetime.datetime
    to: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        columns = self.columns

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        row_count = self.row_count

        truncated = self.truncated

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "columns": columns,
                "rows": rows,
                "rowCount": row_count,
                "truncated": truncated,
                "from": from_,
                "to": to,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.explore_result_row import ExploreResultRow  # noqa: PLC0415

        d = dict(src_dict)
        columns = cast(list[str], d.pop("columns"))

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = ExploreResultRow.from_dict(rows_item_data)

            rows.append(rows_item)

        row_count = d.pop("rowCount")

        truncated = d.pop("truncated")

        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        to = datetime.datetime.fromisoformat(d.pop("to"))

        explore_result = cls(
            columns=columns,
            rows=rows,
            row_count=row_count,
            truncated=truncated,
            from_=from_,
            to=to,
        )

        explore_result.additional_properties = d
        return explore_result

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
