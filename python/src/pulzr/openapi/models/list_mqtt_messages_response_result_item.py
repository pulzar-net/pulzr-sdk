from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.event_envelope import EventEnvelope


T = TypeVar("T", bound="ListMqttMessagesResponseResultItem")


@_attrs_define
class ListMqttMessagesResponseResultItem:
    """
    Attributes:
        topic (str):
        payload (EventEnvelope): Every event, wherever it arrives: a webhook body, a stream message, a page of the log,
            an agent's trigger.
            Delivery is at least once; deduplicate on `id`. `apiVersion` names the shape of `data`: fields may be added
            under one version, never removed or renamed.
    """

    topic: str
    payload: EventEnvelope
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        topic = self.topic

        payload = self.payload.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "topic": topic,
                "payload": payload,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_envelope import EventEnvelope  # noqa: PLC0415

        d = dict(src_dict)
        topic = d.pop("topic")

        payload = EventEnvelope.from_dict(d.pop("payload"))

        list_mqtt_messages_response_result_item = cls(
            topic=topic,
            payload=payload,
        )

        list_mqtt_messages_response_result_item.additional_properties = d
        return list_mqtt_messages_response_result_item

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
