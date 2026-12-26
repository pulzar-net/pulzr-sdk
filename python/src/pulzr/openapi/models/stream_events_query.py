from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StreamEventsQuery")


@_attrs_define
class StreamEventsQuery:
    """
    Attributes:
        after (str | Unset): Cursor to resume after. `Last-Event-ID` wins when both are sent.
        types (str | Unset): Comma-separated event types.
        subject (str | Unset): A device EUI or gateway id.
    """

    after: str | Unset = UNSET
    types: str | Unset = UNSET
    subject: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        after = self.after

        types = self.types

        subject = self.subject

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if after is not UNSET:
            field_dict["after"] = after
        if types is not UNSET:
            field_dict["types"] = types
        if subject is not UNSET:
            field_dict["subject"] = subject

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        after = d.pop("after", UNSET)

        types = d.pop("types", UNSET)

        subject = d.pop("subject", UNSET)

        stream_events_query = cls(
            after=after,
            types=types,
            subject=subject,
        )

        stream_events_query.additional_properties = d
        return stream_events_query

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
