from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.event_envelope_type import EventEnvelopeType, check_event_envelope_type

if TYPE_CHECKING:
    from ..models.event_envelope_data import EventEnvelopeData


T = TypeVar("T", bound="EventEnvelope")


@_attrs_define
class EventEnvelope:
    """Every event, wherever it arrives: a webhook body, a stream message, a page of the log, an agent's trigger.
    Delivery is at least once; deduplicate on `id`. `apiVersion` names the shape of `data`: fields may be added
    under one version, never removed or renamed.

        Attributes:
            id (str):
            type_ (EventEnvelopeType):
            api_version (str):
            created_at (datetime.datetime): UTC with milliseconds and `Z`.
            org (str): Organization alias.
            subject (None | str): The device EUI or gateway id the event is about.
            data (EventEnvelopeData): Per type; see `GET /api/v1/events/types`.
    """

    id: str
    type_: EventEnvelopeType
    api_version: str
    created_at: datetime.datetime
    org: str
    subject: None | str
    data: EventEnvelopeData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_: str = self.type_

        api_version = self.api_version

        created_at = self.created_at.isoformat()

        org = self.org

        subject: None | str
        subject = self.subject

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "apiVersion": api_version,
                "createdAt": created_at,
                "org": org,
                "subject": subject,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_envelope_data import EventEnvelopeData  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = check_event_envelope_type(d.pop("type"))

        api_version = d.pop("apiVersion")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        org = d.pop("org")

        def _parse_subject(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subject = _parse_subject(d.pop("subject"))

        data = EventEnvelopeData.from_dict(d.pop("data"))

        event_envelope = cls(
            id=id,
            type_=type_,
            api_version=api_version,
            created_at=created_at,
            org=org,
            subject=subject,
            data=data,
        )

        event_envelope.additional_properties = d
        return event_envelope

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
