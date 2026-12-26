from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_triggers_event import AgentTriggersEvent


T = TypeVar("T", bound="AgentTriggers")


@_attrs_define
class AgentTriggers:
    """
    Attributes:
        events (list[AgentTriggersEvent] | Unset):
        schedule (None | str | Unset): 5-field cron, UTC. At most every 15 minutes.
        debounce_minutes (int | Unset):  Default: 30.
    """

    events: list[AgentTriggersEvent] | Unset = UNSET
    schedule: None | str | Unset = UNSET
    debounce_minutes: int | Unset = 30
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = []
            for events_item_data in self.events:
                events_item = events_item_data.to_dict()
                events.append(events_item)

        schedule: None | str | Unset
        if isinstance(self.schedule, Unset):
            schedule = UNSET
        else:
            schedule = self.schedule

        debounce_minutes = self.debounce_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if events is not UNSET:
            field_dict["events"] = events
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if debounce_minutes is not UNSET:
            field_dict["debounceMinutes"] = debounce_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_triggers_event import AgentTriggersEvent  # noqa: PLC0415

        d = dict(src_dict)
        _events = d.pop("events", UNSET)
        events: list[AgentTriggersEvent] | Unset = UNSET
        if _events is not UNSET:
            events = []
            for events_item_data in _events:
                events_item = AgentTriggersEvent.from_dict(events_item_data)

                events.append(events_item)

        def _parse_schedule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule = _parse_schedule(d.pop("schedule", UNSET))

        debounce_minutes = d.pop("debounceMinutes", UNSET)

        agent_triggers = cls(
            events=events,
            schedule=schedule,
            debounce_minutes=debounce_minutes,
        )

        agent_triggers.additional_properties = d
        return agent_triggers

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
