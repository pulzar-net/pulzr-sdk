from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.run_effort_type_0 import RunEffortType0, check_run_effort_type_0
from ..models.run_status import RunStatus, check_run_status
from ..models.run_trigger import RunTrigger, check_run_trigger

if TYPE_CHECKING:
    from ..models.run_usage import RunUsage


T = TypeVar("T", bound="Run")


@_attrs_define
class Run:
    """
    Attributes:
        id (UUID):
        thread_id (None | UUID):
        agent_id (None | UUID): Null for the assistant.
        agent_name (None | str):
        trigger (RunTrigger):
        trigger_event_id (None | str):
        trigger_subject (None | str):
        status (RunStatus):
        model (None | str):
        effort (None | RunEffortType0):
        usage (RunUsage):
        stop_reason (None | str):
        error (None | str):
        created_at (datetime.datetime):
        started_at (datetime.datetime | None):
        finished_at (datetime.datetime | None):
    """

    id: UUID
    thread_id: None | UUID
    agent_id: None | UUID
    agent_name: None | str
    trigger: RunTrigger
    trigger_event_id: None | str
    trigger_subject: None | str
    status: RunStatus
    model: None | str
    effort: None | RunEffortType0
    usage: RunUsage
    stop_reason: None | str
    error: None | str
    created_at: datetime.datetime
    started_at: datetime.datetime | None
    finished_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        thread_id: None | str
        if isinstance(self.thread_id, UUID):
            thread_id = str(self.thread_id)
        else:
            thread_id = self.thread_id

        agent_id: None | str
        if isinstance(self.agent_id, UUID):
            agent_id = str(self.agent_id)
        else:
            agent_id = self.agent_id

        agent_name: None | str
        agent_name = self.agent_name

        trigger: str = self.trigger

        trigger_event_id: None | str
        trigger_event_id = self.trigger_event_id

        trigger_subject: None | str
        trigger_subject = self.trigger_subject

        status: str = self.status

        model: None | str
        model = self.model

        effort: None | str
        if isinstance(self.effort, str):
            effort = self.effort
        else:
            effort = self.effort

        usage = self.usage.to_dict()

        stop_reason: None | str
        stop_reason = self.stop_reason

        error: None | str
        error = self.error

        created_at = self.created_at.isoformat()

        started_at: None | str
        if isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        finished_at: None | str
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "threadId": thread_id,
                "agentId": agent_id,
                "agentName": agent_name,
                "trigger": trigger,
                "triggerEventId": trigger_event_id,
                "triggerSubject": trigger_subject,
                "status": status,
                "model": model,
                "effort": effort,
                "usage": usage,
                "stopReason": stop_reason,
                "error": error,
                "createdAt": created_at,
                "startedAt": started_at,
                "finishedAt": finished_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_usage import RunUsage  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_thread_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                thread_id_type_0 = UUID(data)

                return thread_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        thread_id = _parse_thread_id(d.pop("threadId"))

        def _parse_agent_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_id_type_0 = UUID(data)

                return agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        agent_id = _parse_agent_id(d.pop("agentId"))

        def _parse_agent_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        agent_name = _parse_agent_name(d.pop("agentName"))

        trigger = check_run_trigger(d.pop("trigger"))

        def _parse_trigger_event_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trigger_event_id = _parse_trigger_event_id(d.pop("triggerEventId"))

        def _parse_trigger_subject(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trigger_subject = _parse_trigger_subject(d.pop("triggerSubject"))

        status = check_run_status(d.pop("status"))

        def _parse_model(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        model = _parse_model(d.pop("model"))

        def _parse_effort(data: object) -> None | RunEffortType0:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effort_type_0 = check_run_effort_type_0(data)

                return effort_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RunEffortType0, data)

        effort = _parse_effort(d.pop("effort"))

        usage = RunUsage.from_dict(d.pop("usage"))

        def _parse_stop_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stop_reason = _parse_stop_reason(d.pop("stopReason"))

        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_started_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        started_at = _parse_started_at(d.pop("startedAt"))

        def _parse_finished_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        finished_at = _parse_finished_at(d.pop("finishedAt"))

        run = cls(
            id=id,
            thread_id=thread_id,
            agent_id=agent_id,
            agent_name=agent_name,
            trigger=trigger,
            trigger_event_id=trigger_event_id,
            trigger_subject=trigger_subject,
            status=status,
            model=model,
            effort=effort,
            usage=usage,
            stop_reason=stop_reason,
            error=error,
            created_at=created_at,
            started_at=started_at,
            finished_at=finished_at,
        )

        run.additional_properties = d
        return run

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
