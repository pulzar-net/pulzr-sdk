from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListEventsQuery")


@_attrs_define
class ListEventsQuery:
    """
    Attributes:
        after (str | Unset): Cursor to read after (exclusive).
        before (str | Unset): Cursor to read before (exclusive), or `now`.
        types (str | Unset): Comma-separated event types. An unknown type is a 400.
        subject (str | Unset): A device EUI or gateway id. Matched lower-case.
        limit (int | Unset):  Default: 100.
    """

    after: str | Unset = UNSET
    before: str | Unset = UNSET
    types: str | Unset = UNSET
    subject: str | Unset = UNSET
    limit: int | Unset = 100
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        after = self.after

        before = self.before

        types = self.types

        subject = self.subject

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if after is not UNSET:
            field_dict["after"] = after
        if before is not UNSET:
            field_dict["before"] = before
        if types is not UNSET:
            field_dict["types"] = types
        if subject is not UNSET:
            field_dict["subject"] = subject
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        after = d.pop("after", UNSET)

        before = d.pop("before", UNSET)

        types = d.pop("types", UNSET)

        subject = d.pop("subject", UNSET)

        limit = d.pop("limit", UNSET)

        list_events_query = cls(
            after=after,
            before=before,
            types=types,
            subject=subject,
            limit=limit,
        )

        list_events_query.additional_properties = d
        return list_events_query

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
