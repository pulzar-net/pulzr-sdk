from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StreamUplinksHeaders")


@_attrs_define
class StreamUplinksHeaders:
    """
    Attributes:
        last_event_id (datetime.datetime | Unset):
    """

    last_event_id: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        last_event_id: str | Unset = UNSET
        if not isinstance(self.last_event_id, Unset):
            last_event_id = self.last_event_id.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if last_event_id is not UNSET:
            field_dict["Last-Event-ID"] = last_event_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _last_event_id = d.pop("Last-Event-ID", UNSET)
        last_event_id: datetime.datetime | Unset
        if isinstance(_last_event_id, Unset):
            last_event_id = UNSET
        else:
            last_event_id = datetime.datetime.fromisoformat(_last_event_id)

        stream_uplinks_headers = cls(
            last_event_id=last_event_id,
        )

        stream_uplinks_headers.additional_properties = d
        return stream_uplinks_headers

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
