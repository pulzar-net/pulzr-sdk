from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.webhook_delivery_status import (
    WebhookDeliveryStatus,
    check_webhook_delivery_status,
)

if TYPE_CHECKING:
    from ..models.webhook_delivery_request import WebhookDeliveryRequest
    from ..models.webhook_delivery_response import WebhookDeliveryResponse


T = TypeVar("T", bound="WebhookDelivery")


@_attrs_define
class WebhookDelivery:
    """
    Attributes:
        id (UUID):
        endpoint_id (UUID):
        event_id (str):
        event_type (str):
        status (WebhookDeliveryStatus): `failed` is waiting to retry; `abandoned` will not be retried.
        attempt (int):
        max_attempts (int):
        next_attempt_at (datetime.datetime | None):
        last_attempt_at (datetime.datetime | None):
        latency_ms (int | None):
        error (None | str):
        request (WebhookDeliveryRequest):
        response (WebhookDeliveryResponse):
        created_at (datetime.datetime):
    """

    id: UUID
    endpoint_id: UUID
    event_id: str
    event_type: str
    status: WebhookDeliveryStatus
    attempt: int
    max_attempts: int
    next_attempt_at: datetime.datetime | None
    last_attempt_at: datetime.datetime | None
    latency_ms: int | None
    error: None | str
    request: WebhookDeliveryRequest
    response: WebhookDeliveryResponse
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        endpoint_id = str(self.endpoint_id)

        event_id = self.event_id

        event_type = self.event_type

        status: str = self.status

        attempt = self.attempt

        max_attempts = self.max_attempts

        next_attempt_at: None | str
        if isinstance(self.next_attempt_at, datetime.datetime):
            next_attempt_at = self.next_attempt_at.isoformat()
        else:
            next_attempt_at = self.next_attempt_at

        last_attempt_at: None | str
        if isinstance(self.last_attempt_at, datetime.datetime):
            last_attempt_at = self.last_attempt_at.isoformat()
        else:
            last_attempt_at = self.last_attempt_at

        latency_ms: int | None
        latency_ms = self.latency_ms

        error: None | str
        error = self.error

        request = self.request.to_dict()

        response = self.response.to_dict()

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "endpointId": endpoint_id,
                "eventId": event_id,
                "eventType": event_type,
                "status": status,
                "attempt": attempt,
                "maxAttempts": max_attempts,
                "nextAttemptAt": next_attempt_at,
                "lastAttemptAt": last_attempt_at,
                "latencyMs": latency_ms,
                "error": error,
                "request": request,
                "response": response,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_delivery_request import WebhookDeliveryRequest  # noqa: PLC0415
        from ..models.webhook_delivery_response import WebhookDeliveryResponse  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        endpoint_id = UUID(d.pop("endpointId"))

        event_id = d.pop("eventId")

        event_type = d.pop("eventType")

        status = check_webhook_delivery_status(d.pop("status"))

        attempt = d.pop("attempt")

        max_attempts = d.pop("maxAttempts")

        def _parse_next_attempt_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_attempt_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_attempt_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        next_attempt_at = _parse_next_attempt_at(d.pop("nextAttemptAt"))

        def _parse_last_attempt_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_attempt_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_attempt_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_attempt_at = _parse_last_attempt_at(d.pop("lastAttemptAt"))

        def _parse_latency_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        latency_ms = _parse_latency_ms(d.pop("latencyMs"))

        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))

        request = WebhookDeliveryRequest.from_dict(d.pop("request"))

        response = WebhookDeliveryResponse.from_dict(d.pop("response"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        webhook_delivery = cls(
            id=id,
            endpoint_id=endpoint_id,
            event_id=event_id,
            event_type=event_type,
            status=status,
            attempt=attempt,
            max_attempts=max_attempts,
            next_attempt_at=next_attempt_at,
            last_attempt_at=last_attempt_at,
            latency_ms=latency_ms,
            error=error,
            request=request,
            response=response,
            created_at=created_at,
        )

        webhook_delivery.additional_properties = d
        return webhook_delivery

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
