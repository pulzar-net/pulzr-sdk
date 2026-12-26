from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.integration_request import IntegrationRequest


T = TypeVar("T", bound="SendIntegrationTestResponse")


@_attrs_define
class SendIntegrationTestResponse:
    """
    Attributes:
        delivery_id (UUID):
        event_id (str):
        request (IntegrationRequest): A request as rendered for a person, credentials masked as `****`.
    """

    delivery_id: UUID
    event_id: str
    request: IntegrationRequest
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivery_id = str(self.delivery_id)

        event_id = self.event_id

        request = self.request.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deliveryId": delivery_id,
                "eventId": event_id,
                "request": request,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_request import IntegrationRequest  # noqa: PLC0415

        d = dict(src_dict)
        delivery_id = UUID(d.pop("deliveryId"))

        event_id = d.pop("eventId")

        request = IntegrationRequest.from_dict(d.pop("request"))

        send_integration_test_response = cls(
            delivery_id=delivery_id,
            event_id=event_id,
            request=request,
        )

        send_integration_test_response.additional_properties = d
        return send_integration_test_response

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
