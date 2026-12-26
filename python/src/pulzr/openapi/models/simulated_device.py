from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SimulatedDevice")


@_attrs_define
class SimulatedDevice:
    """
    Attributes:
        dev_eui (str | Unset):
        name (str | Unset):
        simulation_id (UUID | Unset):
        enabled (bool | Unset):
        pending_action (None | str | Unset): A triggered action not yet sent.
        next_due_at (datetime.datetime | None | Unset):
        last_sent_at (datetime.datetime | None | Unset):
        created_at (datetime.datetime | Unset):
    """

    dev_eui: str | Unset = UNSET
    name: str | Unset = UNSET
    simulation_id: UUID | Unset = UNSET
    enabled: bool | Unset = UNSET
    pending_action: None | str | Unset = UNSET
    next_due_at: datetime.datetime | None | Unset = UNSET
    last_sent_at: datetime.datetime | None | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name = self.name

        simulation_id: str | Unset = UNSET
        if not isinstance(self.simulation_id, Unset):
            simulation_id = str(self.simulation_id)

        enabled = self.enabled

        pending_action: None | str | Unset
        if isinstance(self.pending_action, Unset):
            pending_action = UNSET
        else:
            pending_action = self.pending_action

        next_due_at: None | str | Unset
        if isinstance(self.next_due_at, Unset):
            next_due_at = UNSET
        elif isinstance(self.next_due_at, datetime.datetime):
            next_due_at = self.next_due_at.isoformat()
        else:
            next_due_at = self.next_due_at

        last_sent_at: None | str | Unset
        if isinstance(self.last_sent_at, Unset):
            last_sent_at = UNSET
        elif isinstance(self.last_sent_at, datetime.datetime):
            last_sent_at = self.last_sent_at.isoformat()
        else:
            last_sent_at = self.last_sent_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if name is not UNSET:
            field_dict["name"] = name
        if simulation_id is not UNSET:
            field_dict["simulationId"] = simulation_id
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if pending_action is not UNSET:
            field_dict["pendingAction"] = pending_action
        if next_due_at is not UNSET:
            field_dict["nextDueAt"] = next_due_at
        if last_sent_at is not UNSET:
            field_dict["lastSentAt"] = last_sent_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        name = d.pop("name", UNSET)

        _simulation_id = d.pop("simulationId", UNSET)
        simulation_id: UUID | Unset
        if isinstance(_simulation_id, Unset):
            simulation_id = UNSET
        else:
            simulation_id = UUID(_simulation_id)

        enabled = d.pop("enabled", UNSET)

        def _parse_pending_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pending_action = _parse_pending_action(d.pop("pendingAction", UNSET))

        def _parse_next_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_due_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        next_due_at = _parse_next_due_at(d.pop("nextDueAt", UNSET))

        def _parse_last_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_sent_at = _parse_last_sent_at(d.pop("lastSentAt", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        simulated_device = cls(
            dev_eui=dev_eui,
            name=name,
            simulation_id=simulation_id,
            enabled=enabled,
            pending_action=pending_action,
            next_due_at=next_due_at,
            last_sent_at=last_sent_at,
            created_at=created_at,
        )

        simulated_device.additional_properties = d
        return simulated_device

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
