from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_template_autonomy import (
    AgentTemplateAutonomy,
    check_agent_template_autonomy,
)

if TYPE_CHECKING:
    from ..models.agent_triggers import AgentTriggers


T = TypeVar("T", bound="AgentTemplate")


@_attrs_define
class AgentTemplate:
    """
    Attributes:
        id (str):
        name (str):
        description (str):
        instructions (str):
        triggers (AgentTriggers):
        autonomy (AgentTemplateAutonomy):
        scopes (list[str]):
        effort (str):
    """

    id: str
    name: str
    description: str
    instructions: str
    triggers: AgentTriggers
    autonomy: AgentTemplateAutonomy
    scopes: list[str]
    effort: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        instructions = self.instructions

        triggers = self.triggers.to_dict()

        autonomy: str = self.autonomy

        scopes = self.scopes

        effort = self.effort

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "instructions": instructions,
                "triggers": triggers,
                "autonomy": autonomy,
                "scopes": scopes,
                "effort": effort,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_triggers import AgentTriggers  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        description = d.pop("description")

        instructions = d.pop("instructions")

        triggers = AgentTriggers.from_dict(d.pop("triggers"))

        autonomy = check_agent_template_autonomy(d.pop("autonomy"))

        scopes = cast(list[str], d.pop("scopes"))

        effort = d.pop("effort")

        agent_template = cls(
            id=id,
            name=name,
            description=description,
            instructions=instructions,
            triggers=triggers,
            autonomy=autonomy,
            scopes=scopes,
            effort=effort,
        )

        agent_template.additional_properties = d
        return agent_template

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
