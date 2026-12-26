from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_action_requested_data_action_item import (
        AgentActionRequestedDataActionItem,
    )
    from ..models.agent_action_requested_data_agent import AgentActionRequestedDataAgent


T = TypeVar("T", bound="AgentActionRequestedData")


@_attrs_define
class AgentActionRequestedData:
    """
    Attributes:
        agent (AgentActionRequestedDataAgent):
        run (str):
        action (list[AgentActionRequestedDataActionItem]): The tools without their input.
        finding (str): The approval-needed finding's id.
    """

    agent: AgentActionRequestedDataAgent
    run: str
    action: list[AgentActionRequestedDataActionItem]
    finding: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.to_dict()

        run = self.run

        action = []
        for action_item_data in self.action:
            action_item = action_item_data.to_dict()
            action.append(action_item)

        finding = self.finding

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent": agent,
                "run": run,
                "action": action,
                "finding": finding,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_action_requested_data_action_item import (
            AgentActionRequestedDataActionItem,  # noqa: PLC0415
        )
        from ..models.agent_action_requested_data_agent import (
            AgentActionRequestedDataAgent,  # noqa: PLC0415
        )

        d = dict(src_dict)
        agent = AgentActionRequestedDataAgent.from_dict(d.pop("agent"))

        run = d.pop("run")

        action = []
        _action = d.pop("action")
        for action_item_data in _action:
            action_item = AgentActionRequestedDataActionItem.from_dict(action_item_data)

            action.append(action_item)

        finding = d.pop("finding")

        agent_action_requested_data = cls(
            agent=agent,
            run=run,
            action=action,
            finding=finding,
        )

        agent_action_requested_data.additional_properties = d
        return agent_action_requested_data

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
