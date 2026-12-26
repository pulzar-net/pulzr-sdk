from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.simulated_device import SimulatedDevice
    from ..models.simulation_behaviours import SimulationBehaviours


T = TypeVar("T", bound="Simulation")


@_attrs_define
class Simulation:
    """
    Attributes:
        id (UUID | Unset):
        name (str | Unset):
        device_type_id (UUID | Unset):
        device_type_name (str | Unset):
        owns_type (bool | Unset): The type was made for it and goes with it.
        application_id (UUID | Unset):
        behaviours (SimulationBehaviours | Unset): Per field, in the field's own unit: occupancy (a parking day), toggle
            (events per busy hour), daily (min to max, peaking at peakHour or following the working day), walk (bounded
            random walk), counter (only goes up, perHour in a busy hour), drain (from start, perDay lower, never under
            floor), constant. null leaves a field out; a field not named gets its quantity's default.
        flippable (list[str] | Unset):
        interval_seconds (int | Unset):
        utc_offset_minutes (int | Unset):
        quiet_per_week (float | Unset):
        expires_at (datetime.datetime | Unset):
        created_by (None | str | Unset):
        created_at (datetime.datetime | Unset):
        devices (list[SimulatedDevice] | Unset):
    """

    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    device_type_id: UUID | Unset = UNSET
    device_type_name: str | Unset = UNSET
    owns_type: bool | Unset = UNSET
    application_id: UUID | Unset = UNSET
    behaviours: SimulationBehaviours | Unset = UNSET
    flippable: list[str] | Unset = UNSET
    interval_seconds: int | Unset = UNSET
    utc_offset_minutes: int | Unset = UNSET
    quiet_per_week: float | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    created_by: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    devices: list[SimulatedDevice] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        device_type_id: str | Unset = UNSET
        if not isinstance(self.device_type_id, Unset):
            device_type_id = str(self.device_type_id)

        device_type_name = self.device_type_name

        owns_type = self.owns_type

        application_id: str | Unset = UNSET
        if not isinstance(self.application_id, Unset):
            application_id = str(self.application_id)

        behaviours: dict[str, Any] | Unset = UNSET
        if not isinstance(self.behaviours, Unset):
            behaviours = self.behaviours.to_dict()

        flippable: list[str] | Unset = UNSET
        if not isinstance(self.flippable, Unset):
            flippable = self.flippable

        interval_seconds = self.interval_seconds

        utc_offset_minutes = self.utc_offset_minutes

        quiet_per_week = self.quiet_per_week

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        devices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = []
            for devices_item_data in self.devices:
                devices_item = devices_item_data.to_dict()
                devices.append(devices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if device_type_name is not UNSET:
            field_dict["deviceTypeName"] = device_type_name
        if owns_type is not UNSET:
            field_dict["ownsType"] = owns_type
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if behaviours is not UNSET:
            field_dict["behaviours"] = behaviours
        if flippable is not UNSET:
            field_dict["flippable"] = flippable
        if interval_seconds is not UNSET:
            field_dict["intervalSeconds"] = interval_seconds
        if utc_offset_minutes is not UNSET:
            field_dict["utcOffsetMinutes"] = utc_offset_minutes
        if quiet_per_week is not UNSET:
            field_dict["quietPerWeek"] = quiet_per_week
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if devices is not UNSET:
            field_dict["devices"] = devices

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.simulated_device import SimulatedDevice  # noqa: PLC0415
        from ..models.simulation_behaviours import SimulationBehaviours  # noqa: PLC0415

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        _device_type_id = d.pop("deviceTypeId", UNSET)
        device_type_id: UUID | Unset
        if isinstance(_device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = UUID(_device_type_id)

        device_type_name = d.pop("deviceTypeName", UNSET)

        owns_type = d.pop("ownsType", UNSET)

        _application_id = d.pop("applicationId", UNSET)
        application_id: UUID | Unset
        if isinstance(_application_id, Unset):
            application_id = UNSET
        else:
            application_id = UUID(_application_id)

        _behaviours = d.pop("behaviours", UNSET)
        behaviours: SimulationBehaviours | Unset
        if isinstance(_behaviours, Unset):
            behaviours = UNSET
        else:
            behaviours = SimulationBehaviours.from_dict(_behaviours)

        flippable = cast(list[str], d.pop("flippable", UNSET))

        interval_seconds = d.pop("intervalSeconds", UNSET)

        utc_offset_minutes = d.pop("utcOffsetMinutes", UNSET)

        quiet_per_week = d.pop("quietPerWeek", UNSET)

        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _devices = d.pop("devices", UNSET)
        devices: list[SimulatedDevice] | Unset = UNSET
        if _devices is not UNSET:
            devices = []
            for devices_item_data in _devices:
                devices_item = SimulatedDevice.from_dict(devices_item_data)

                devices.append(devices_item)

        simulation = cls(
            id=id,
            name=name,
            device_type_id=device_type_id,
            device_type_name=device_type_name,
            owns_type=owns_type,
            application_id=application_id,
            behaviours=behaviours,
            flippable=flippable,
            interval_seconds=interval_seconds,
            utc_offset_minutes=utc_offset_minutes,
            quiet_per_week=quiet_per_week,
            expires_at=expires_at,
            created_by=created_by,
            created_at=created_at,
            devices=devices,
        )

        simulation.additional_properties = d
        return simulation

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
