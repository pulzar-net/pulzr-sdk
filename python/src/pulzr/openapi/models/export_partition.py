from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExportPartition")


@_attrs_define
class ExportPartition:
    """
    Attributes:
        table (str | Unset):
        start (datetime.datetime | Unset):
        rows (int | Unset):
        bytes_ (int | Unset):
        key (str | Unset):
        written_at (datetime.datetime | Unset):
    """

    table: str | Unset = UNSET
    start: datetime.datetime | Unset = UNSET
    rows: int | Unset = UNSET
    bytes_: int | Unset = UNSET
    key: str | Unset = UNSET
    written_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        table = self.table

        start: str | Unset = UNSET
        if not isinstance(self.start, Unset):
            start = self.start.isoformat()

        rows = self.rows

        bytes_ = self.bytes_

        key = self.key

        written_at: str | Unset = UNSET
        if not isinstance(self.written_at, Unset):
            written_at = self.written_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if table is not UNSET:
            field_dict["table"] = table
        if start is not UNSET:
            field_dict["start"] = start
        if rows is not UNSET:
            field_dict["rows"] = rows
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_
        if key is not UNSET:
            field_dict["key"] = key
        if written_at is not UNSET:
            field_dict["writtenAt"] = written_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        table = d.pop("table", UNSET)

        _start = d.pop("start", UNSET)
        start: datetime.datetime | Unset
        if isinstance(_start, Unset):
            start = UNSET
        else:
            start = datetime.datetime.fromisoformat(_start)

        rows = d.pop("rows", UNSET)

        bytes_ = d.pop("bytes", UNSET)

        key = d.pop("key", UNSET)

        _written_at = d.pop("writtenAt", UNSET)
        written_at: datetime.datetime | Unset
        if isinstance(_written_at, Unset):
            written_at = UNSET
        else:
            written_at = datetime.datetime.fromisoformat(_written_at)

        export_partition = cls(
            table=table,
            start=start,
            rows=rows,
            bytes_=bytes_,
            key=key,
            written_at=written_at,
        )

        export_partition.additional_properties = d
        return export_partition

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
