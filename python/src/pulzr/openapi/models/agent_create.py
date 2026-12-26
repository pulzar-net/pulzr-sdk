from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_create_autonomy import (
    AgentCreateAutonomy,
    check_agent_create_autonomy,
)
from ..models.agent_create_effort import AgentCreateEffort, check_agent_create_effort
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_triggers import AgentTriggers


T = TypeVar("T", bound="AgentCreate")


@_attrs_define
class AgentCreate:
    """
    Attributes:
        name (str | Unset):
        template (str | Unset): A template id; fields left out come from it.
        instructions (str | Unset):
        triggers (AgentTriggers | Unset):
        autonomy (AgentCreateAutonomy | Unset):  Default: 'observe'.
        scopes (list[str] | Unset):
        effort (AgentCreateEffort | Unset):  Default: 'high'.
        enabled (bool | Unset):  Default: True.
    """

    name: str | Unset = UNSET
    template: str | Unset = UNSET
    instructions: str | Unset = UNSET
    triggers: AgentTriggers | Unset = UNSET
    autonomy: AgentCreateAutonomy | Unset = "observe"
    scopes: list[str] | Unset = UNSET
    effort: AgentCreateEffort | Unset = "high"
    enabled: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        template = self.template

        instructions = self.instructions

        triggers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.triggers, Unset):
            triggers = self.triggers.to_dict()

        autonomy: str | Unset = UNSET
        if not isinstance(self.autonomy, Unset):
            autonomy = self.autonomy

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = self.scopes

        effort: str | Unset = UNSET
        if not isinstance(self.effort, Unset):
            effort = self.effort

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if template is not UNSET:
            field_dict["template"] = template
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if triggers is not UNSET:
            field_dict["triggers"] = triggers
        if autonomy is not UNSET:
            field_dict["autonomy"] = autonomy
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if effort is not UNSET:
            field_dict["effort"] = effort
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_triggers import AgentTriggers  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        template = d.pop("template", UNSET)

        instructions = d.pop("instructions", UNSET)

        _triggers = d.pop("triggers", UNSET)
        triggers: AgentTriggers | Unset
        if isinstance(_triggers, Unset):
            triggers = UNSET
        else:
            triggers = AgentTriggers.from_dict(_triggers)

        _autonomy = d.pop("autonomy", UNSET)
        autonomy: AgentCreateAutonomy | Unset
        if isinstance(_autonomy, Unset):
            autonomy = UNSET
        else:
            autonomy = check_agent_create_autonomy(_autonomy)

        scopes = cast(list[str], d.pop("scopes", UNSET))

        _effort = d.pop("effort", UNSET)
        effort: AgentCreateEffort | Unset
        if isinstance(_effort, Unset):
            effort = UNSET
        else:
            effort = check_agent_create_effort(_effort)

        enabled = d.pop("enabled", UNSET)

        agent_create = cls(
            name=name,
            template=template,
            instructions=instructions,
            triggers=triggers,
            autonomy=autonomy,
            scopes=scopes,
            effort=effort,
            enabled=enabled,
        )

        agent_create.additional_properties = d
        return agent_create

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
