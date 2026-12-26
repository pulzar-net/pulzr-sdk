from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_action_requested_data_action_item_class import (
    AgentActionRequestedDataActionItemClass,
    check_agent_action_requested_data_action_item_class,
)

T = TypeVar("T", bound="AgentActionRequestedDataActionItem")


@_attrs_define
class AgentActionRequestedDataActionItem:
    """
    Attributes:
        tool (str):
        class_ (AgentActionRequestedDataActionItemClass):
    """

    tool: str
    class_: AgentActionRequestedDataActionItemClass
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tool = self.tool

        class_: str = self.class_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tool": tool,
                "class": class_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tool = d.pop("tool")

        class_ = check_agent_action_requested_data_action_item_class(d.pop("class"))

        agent_action_requested_data_action_item = cls(
            tool=tool,
            class_=class_,
        )

        agent_action_requested_data_action_item.additional_properties = d
        return agent_action_requested_data_action_item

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
