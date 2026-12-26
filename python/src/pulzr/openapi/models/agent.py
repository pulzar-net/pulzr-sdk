from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_autonomy import AgentAutonomy, check_agent_autonomy
from ..models.agent_effort import AgentEffort, check_agent_effort

if TYPE_CHECKING:
    from ..models.agent_triggers import AgentTriggers
    from ..models.run import Run


T = TypeVar("T", bound="Agent")


@_attrs_define
class Agent:
    """
    Attributes:
        id (UUID):
        name (str):
        template (None | str):
        instructions (str):
        triggers (AgentTriggers):
        autonomy (AgentAutonomy): `observe` reads only; `propose` changes wait for a person; `act` changes run,
            deletions still wait.
        scopes (list[str]):
        effort (AgentEffort):
        enabled (bool):
        owner (None | str): Whose key the agent acts through.
        mine (bool):
        key_prefix (None | str):
        last_run_at (datetime.datetime | None):
        next_run_at (datetime.datetime | None):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        open_findings (int):
        last_run (None | Run):
        held (None | str): Why no agent in the organization is being woken (the daily token budget is spent), or null.
    """

    id: UUID
    name: str
    template: None | str
    instructions: str
    triggers: AgentTriggers
    autonomy: AgentAutonomy
    scopes: list[str]
    effort: AgentEffort
    enabled: bool
    owner: None | str
    mine: bool
    key_prefix: None | str
    last_run_at: datetime.datetime | None
    next_run_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    open_findings: int
    last_run: None | Run
    held: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.run import Run  # noqa: PLC0415

        id = str(self.id)

        name = self.name

        template: None | str
        template = self.template

        instructions = self.instructions

        triggers = self.triggers.to_dict()

        autonomy: str = self.autonomy

        scopes = self.scopes

        effort: str = self.effort

        enabled = self.enabled

        owner: None | str
        owner = self.owner

        mine = self.mine

        key_prefix: None | str
        key_prefix = self.key_prefix

        last_run_at: None | str
        if isinstance(self.last_run_at, datetime.datetime):
            last_run_at = self.last_run_at.isoformat()
        else:
            last_run_at = self.last_run_at

        next_run_at: None | str
        if isinstance(self.next_run_at, datetime.datetime):
            next_run_at = self.next_run_at.isoformat()
        else:
            next_run_at = self.next_run_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        open_findings = self.open_findings

        last_run: dict[str, Any] | None
        if isinstance(self.last_run, Run):
            last_run = self.last_run.to_dict()
        else:
            last_run = self.last_run

        held: None | str
        held = self.held

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "template": template,
                "instructions": instructions,
                "triggers": triggers,
                "autonomy": autonomy,
                "scopes": scopes,
                "effort": effort,
                "enabled": enabled,
                "owner": owner,
                "mine": mine,
                "keyPrefix": key_prefix,
                "lastRunAt": last_run_at,
                "nextRunAt": next_run_at,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "openFindings": open_findings,
                "lastRun": last_run,
                "held": held,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_triggers import AgentTriggers  # noqa: PLC0415
        from ..models.run import Run  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        def _parse_template(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        template = _parse_template(d.pop("template"))

        instructions = d.pop("instructions")

        triggers = AgentTriggers.from_dict(d.pop("triggers"))

        autonomy = check_agent_autonomy(d.pop("autonomy"))

        scopes = cast(list[str], d.pop("scopes"))

        effort = check_agent_effort(d.pop("effort"))

        enabled = d.pop("enabled")

        def _parse_owner(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner = _parse_owner(d.pop("owner"))

        mine = d.pop("mine")

        def _parse_key_prefix(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key_prefix = _parse_key_prefix(d.pop("keyPrefix"))

        def _parse_last_run_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_run_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_run_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_run_at = _parse_last_run_at(d.pop("lastRunAt"))

        def _parse_next_run_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_run_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_run_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        next_run_at = _parse_next_run_at(d.pop("nextRunAt"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        open_findings = d.pop("openFindings")

        def _parse_last_run(data: object) -> None | Run:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_run_type_0 = Run.from_dict(data)

                return last_run_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Run, data)

        last_run = _parse_last_run(d.pop("lastRun"))

        def _parse_held(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        held = _parse_held(d.pop("held"))

        agent = cls(
            id=id,
            name=name,
            template=template,
            instructions=instructions,
            triggers=triggers,
            autonomy=autonomy,
            scopes=scopes,
            effort=effort,
            enabled=enabled,
            owner=owner,
            mine=mine,
            key_prefix=key_prefix,
            last_run_at=last_run_at,
            next_run_at=next_run_at,
            created_at=created_at,
            updated_at=updated_at,
            open_findings=open_findings,
            last_run=last_run,
            held=held,
        )

        agent.additional_properties = d
        return agent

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
