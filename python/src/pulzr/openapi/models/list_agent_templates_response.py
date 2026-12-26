from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_template import AgentTemplate
    from ..models.event_type import EventType
    from ..models.list_agent_templates_response_scopes import (
        ListAgentTemplatesResponseScopes,
    )


T = TypeVar("T", bound="ListAgentTemplatesResponse")


@_attrs_define
class ListAgentTemplatesResponse:
    """
    Attributes:
        result (list[AgentTemplate]):
        event_types (list[EventType]):
        scopes (ListAgentTemplatesResponseScopes):
    """

    result: list[AgentTemplate]
    event_types: list[EventType]
    scopes: ListAgentTemplatesResponseScopes
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        event_types = []
        for event_types_item_data in self.event_types:
            event_types_item = event_types_item_data.to_dict()
            event_types.append(event_types_item)

        scopes = self.scopes.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
                "eventTypes": event_types,
                "scopes": scopes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_template import AgentTemplate  # noqa: PLC0415
        from ..models.event_type import EventType  # noqa: PLC0415
        from ..models.list_agent_templates_response_scopes import (
            ListAgentTemplatesResponseScopes,  # noqa: PLC0415
        )

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = AgentTemplate.from_dict(result_item_data)

            result.append(result_item)

        event_types = []
        _event_types = d.pop("eventTypes")
        for event_types_item_data in _event_types:
            event_types_item = EventType.from_dict(event_types_item_data)

            event_types.append(event_types_item)

        scopes = ListAgentTemplatesResponseScopes.from_dict(d.pop("scopes"))

        list_agent_templates_response = cls(
            result=result,
            event_types=event_types,
            scopes=scopes,
        )

        list_agent_templates_response.additional_properties = d
        return list_agent_templates_response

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
