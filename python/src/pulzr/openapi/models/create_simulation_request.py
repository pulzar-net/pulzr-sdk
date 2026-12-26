from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_simulation_request_preset import (
    CreateSimulationRequestPreset,
    check_create_simulation_request_preset,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_simulation_request_field import CreateSimulationRequestField
    from ..models.create_simulation_request_occupancy import (
        CreateSimulationRequestOccupancy,
    )
    from ..models.simulation_behaviours import SimulationBehaviours


T = TypeVar("T", bound="CreateSimulationRequest")


@_attrs_define
class CreateSimulationRequest:
    """Exactly one of `deviceTypeId`, `preset` or `fields`.

    Attributes:
        device_type_id (UUID | Unset): Simulate a device type the organization can use.
        preset (CreateSimulationRequestPreset | Unset):
        fields (list[CreateSimulationRequestField] | Unset): Your own fields; a quantity's canonical unit when none is
            given.
        occupancy (CreateSimulationRequestOccupancy | Unset): With `fields`: which one means occupied.
        behaviours (SimulationBehaviours | Unset): Per field, in the field's own unit: occupancy (a parking day), toggle
            (events per busy hour), daily (min to max, peaking at peakHour or following the working day), walk (bounded
            random walk), counter (only goes up, perHour in a busy hour), drain (from start, perDay lower, never under
            floor), constant. null leaves a field out; a field not named gets its quantity's default.
        count (int | Unset):  Default: 1.
        name (str | Unset):
        interval_seconds (int | Unset):  Default: 900.
        utc_offset_minutes (int | Unset): Whose day the patterns follow. Default: 0.
        expires_in_hours (int | Unset):  Default: 168.
        quiet_per_week (float | Unset): Planned silences of two to four hours a week. Default: 1.0.
    """

    device_type_id: UUID | Unset = UNSET
    preset: CreateSimulationRequestPreset | Unset = UNSET
    fields: list[CreateSimulationRequestField] | Unset = UNSET
    occupancy: CreateSimulationRequestOccupancy | Unset = UNSET
    behaviours: SimulationBehaviours | Unset = UNSET
    count: int | Unset = 1
    name: str | Unset = UNSET
    interval_seconds: int | Unset = 900
    utc_offset_minutes: int | Unset = 0
    expires_in_hours: int | Unset = 168
    quiet_per_week: float | Unset = 1.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_type_id: str | Unset = UNSET
        if not isinstance(self.device_type_id, Unset):
            device_type_id = str(self.device_type_id)

        preset: str | Unset = UNSET
        if not isinstance(self.preset, Unset):
            preset = self.preset

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        occupancy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.occupancy, Unset):
            occupancy = self.occupancy.to_dict()

        behaviours: dict[str, Any] | Unset = UNSET
        if not isinstance(self.behaviours, Unset):
            behaviours = self.behaviours.to_dict()

        count = self.count

        name = self.name

        interval_seconds = self.interval_seconds

        utc_offset_minutes = self.utc_offset_minutes

        expires_in_hours = self.expires_in_hours

        quiet_per_week = self.quiet_per_week

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if preset is not UNSET:
            field_dict["preset"] = preset
        if fields is not UNSET:
            field_dict["fields"] = fields
        if occupancy is not UNSET:
            field_dict["occupancy"] = occupancy
        if behaviours is not UNSET:
            field_dict["behaviours"] = behaviours
        if count is not UNSET:
            field_dict["count"] = count
        if name is not UNSET:
            field_dict["name"] = name
        if interval_seconds is not UNSET:
            field_dict["intervalSeconds"] = interval_seconds
        if utc_offset_minutes is not UNSET:
            field_dict["utcOffsetMinutes"] = utc_offset_minutes
        if expires_in_hours is not UNSET:
            field_dict["expiresInHours"] = expires_in_hours
        if quiet_per_week is not UNSET:
            field_dict["quietPerWeek"] = quiet_per_week

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_simulation_request_field import (
            CreateSimulationRequestField,  # noqa: PLC0415
        )
        from ..models.create_simulation_request_occupancy import (
            CreateSimulationRequestOccupancy,  # noqa: PLC0415
        )
        from ..models.simulation_behaviours import SimulationBehaviours  # noqa: PLC0415

        d = dict(src_dict)
        _device_type_id = d.pop("deviceTypeId", UNSET)
        device_type_id: UUID | Unset
        if isinstance(_device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = UUID(_device_type_id)

        _preset = d.pop("preset", UNSET)
        preset: CreateSimulationRequestPreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = check_create_simulation_request_preset(_preset)

        _fields = d.pop("fields", UNSET)
        fields: list[CreateSimulationRequestField] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = CreateSimulationRequestField.from_dict(fields_item_data)

                fields.append(fields_item)

        _occupancy = d.pop("occupancy", UNSET)
        occupancy: CreateSimulationRequestOccupancy | Unset
        if isinstance(_occupancy, Unset):
            occupancy = UNSET
        else:
            occupancy = CreateSimulationRequestOccupancy.from_dict(_occupancy)

        _behaviours = d.pop("behaviours", UNSET)
        behaviours: SimulationBehaviours | Unset
        if isinstance(_behaviours, Unset):
            behaviours = UNSET
        else:
            behaviours = SimulationBehaviours.from_dict(_behaviours)

        count = d.pop("count", UNSET)

        name = d.pop("name", UNSET)

        interval_seconds = d.pop("intervalSeconds", UNSET)

        utc_offset_minutes = d.pop("utcOffsetMinutes", UNSET)

        expires_in_hours = d.pop("expiresInHours", UNSET)

        quiet_per_week = d.pop("quietPerWeek", UNSET)

        create_simulation_request = cls(
            device_type_id=device_type_id,
            preset=preset,
            fields=fields,
            occupancy=occupancy,
            behaviours=behaviours,
            count=count,
            name=name,
            interval_seconds=interval_seconds,
            utc_offset_minutes=utc_offset_minutes,
            expires_in_hours=expires_in_hours,
            quiet_per_week=quiet_per_week,
        )

        create_simulation_request.additional_properties = d
        return create_simulation_request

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
