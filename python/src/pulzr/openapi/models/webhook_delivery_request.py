from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_envelope import EventEnvelope
    from ..models.webhook_delivery_request_headers_type_0 import (
        WebhookDeliveryRequestHeadersType0,
    )


T = TypeVar("T", bound="WebhookDeliveryRequest")


@_attrs_define
class WebhookDeliveryRequest:
    """
    Attributes:
        headers (None | Unset | WebhookDeliveryRequestHeadersType0):
        body (EventEnvelope | None | Unset):
    """

    headers: None | Unset | WebhookDeliveryRequestHeadersType0 = UNSET
    body: EventEnvelope | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.event_envelope import EventEnvelope  # noqa: PLC0415
        from ..models.webhook_delivery_request_headers_type_0 import (
            WebhookDeliveryRequestHeadersType0,  # noqa: PLC0415
        )

        headers: dict[str, Any] | None | Unset
        if isinstance(self.headers, Unset):
            headers = UNSET
        elif isinstance(self.headers, WebhookDeliveryRequestHeadersType0):
            headers = self.headers.to_dict()
        else:
            headers = self.headers

        body: dict[str, Any] | None | Unset
        if isinstance(self.body, Unset):
            body = UNSET
        elif isinstance(self.body, EventEnvelope):
            body = self.body.to_dict()
        else:
            body = self.body

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if headers is not UNSET:
            field_dict["headers"] = headers
        if body is not UNSET:
            field_dict["body"] = body

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_envelope import EventEnvelope  # noqa: PLC0415
        from ..models.webhook_delivery_request_headers_type_0 import (
            WebhookDeliveryRequestHeadersType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_headers(
            data: object,
        ) -> None | Unset | WebhookDeliveryRequestHeadersType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                headers_type_0 = WebhookDeliveryRequestHeadersType0.from_dict(data)

                return headers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookDeliveryRequestHeadersType0, data)

        headers = _parse_headers(d.pop("headers", UNSET))

        def _parse_body(data: object) -> EventEnvelope | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                body_type_0 = EventEnvelope.from_dict(data)

                return body_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EventEnvelope | None | Unset, data)

        body = _parse_body(d.pop("body", UNSET))

        webhook_delivery_request = cls(
            headers=headers,
            body=body,
        )

        webhook_delivery_request.additional_properties = d
        return webhook_delivery_request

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
