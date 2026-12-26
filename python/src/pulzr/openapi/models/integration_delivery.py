from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.integration_delivery_status import (
    IntegrationDeliveryStatus,
    check_integration_delivery_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_delivery_request import IntegrationDeliveryRequest
    from ..models.integration_delivery_response import IntegrationDeliveryResponse


T = TypeVar("T", bound="IntegrationDelivery")


@_attrs_define
class IntegrationDelivery:
    """
    Attributes:
        id (UUID):
        integration_id (UUID):
        event_id (str): The event's id, `batch_...` for a batch.
        event_type (str): The event type, `integration.test`, or `batch`.
        status (IntegrationDeliveryStatus):
        attempt (int):
        max_attempts (int):
        request (IntegrationDeliveryRequest):
        response (IntegrationDeliveryResponse):
        created_at (datetime.datetime):
        events (int | None | Unset): How many events a batch carried.
        next_attempt_at (datetime.datetime | None | Unset):
        last_attempt_at (datetime.datetime | None | Unset):
        latency_ms (int | None | Unset):
        error (None | str | Unset):
    """

    id: UUID
    integration_id: UUID
    event_id: str
    event_type: str
    status: IntegrationDeliveryStatus
    attempt: int
    max_attempts: int
    request: IntegrationDeliveryRequest
    response: IntegrationDeliveryResponse
    created_at: datetime.datetime
    events: int | None | Unset = UNSET
    next_attempt_at: datetime.datetime | None | Unset = UNSET
    last_attempt_at: datetime.datetime | None | Unset = UNSET
    latency_ms: int | None | Unset = UNSET
    error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        integration_id = str(self.integration_id)

        event_id = self.event_id

        event_type = self.event_type

        status: str = self.status

        attempt = self.attempt

        max_attempts = self.max_attempts

        request = self.request.to_dict()

        response = self.response.to_dict()

        created_at = self.created_at.isoformat()

        events: int | None | Unset
        if isinstance(self.events, Unset):
            events = UNSET
        else:
            events = self.events

        next_attempt_at: None | str | Unset
        if isinstance(self.next_attempt_at, Unset):
            next_attempt_at = UNSET
        elif isinstance(self.next_attempt_at, datetime.datetime):
            next_attempt_at = self.next_attempt_at.isoformat()
        else:
            next_attempt_at = self.next_attempt_at

        last_attempt_at: None | str | Unset
        if isinstance(self.last_attempt_at, Unset):
            last_attempt_at = UNSET
        elif isinstance(self.last_attempt_at, datetime.datetime):
            last_attempt_at = self.last_attempt_at.isoformat()
        else:
            last_attempt_at = self.last_attempt_at

        latency_ms: int | None | Unset
        if isinstance(self.latency_ms, Unset):
            latency_ms = UNSET
        else:
            latency_ms = self.latency_ms

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "integrationId": integration_id,
                "eventId": event_id,
                "eventType": event_type,
                "status": status,
                "attempt": attempt,
                "maxAttempts": max_attempts,
                "request": request,
                "response": response,
                "createdAt": created_at,
            }
        )
        if events is not UNSET:
            field_dict["events"] = events
        if next_attempt_at is not UNSET:
            field_dict["nextAttemptAt"] = next_attempt_at
        if last_attempt_at is not UNSET:
            field_dict["lastAttemptAt"] = last_attempt_at
        if latency_ms is not UNSET:
            field_dict["latencyMs"] = latency_ms
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_delivery_request import IntegrationDeliveryRequest  # noqa: PLC0415
        from ..models.integration_delivery_response import IntegrationDeliveryResponse  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        integration_id = UUID(d.pop("integrationId"))

        event_id = d.pop("eventId")

        event_type = d.pop("eventType")

        status = check_integration_delivery_status(d.pop("status"))

        attempt = d.pop("attempt")

        max_attempts = d.pop("maxAttempts")

        request = IntegrationDeliveryRequest.from_dict(d.pop("request"))

        response = IntegrationDeliveryResponse.from_dict(d.pop("response"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_events(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        events = _parse_events(d.pop("events", UNSET))

        def _parse_next_attempt_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_attempt_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_attempt_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        next_attempt_at = _parse_next_attempt_at(d.pop("nextAttemptAt", UNSET))

        def _parse_last_attempt_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_attempt_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_attempt_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_attempt_at = _parse_last_attempt_at(d.pop("lastAttemptAt", UNSET))

        def _parse_latency_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        latency_ms = _parse_latency_ms(d.pop("latencyMs", UNSET))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        integration_delivery = cls(
            id=id,
            integration_id=integration_id,
            event_id=event_id,
            event_type=event_type,
            status=status,
            attempt=attempt,
            max_attempts=max_attempts,
            request=request,
            response=response,
            created_at=created_at,
            events=events,
            next_attempt_at=next_attempt_at,
            last_attempt_at=last_attempt_at,
            latency_ms=latency_ms,
            error=error,
        )

        integration_delivery.additional_properties = d
        return integration_delivery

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
