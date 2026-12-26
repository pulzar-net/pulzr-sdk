from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.simulation_behaviours import SimulationBehaviours


T = TypeVar("T", bound="UpdateSimulationRequest")


@_attrs_define
class UpdateSimulationRequest:
    """
    Attributes:
        name (str | Unset):
        enabled (bool | Unset):
        interval_seconds (int | Unset):
        extend_hours (int | Unset):
        behaviours (SimulationBehaviours | Unset): Per field, in the field's own unit: occupancy (a parking day), toggle
            (events per busy hour), daily (min to max, peaking at peakHour or following the working day), walk (bounded
            random walk), counter (only goes up, perHour in a busy hour), drain (from start, perDay lower, never under
            floor), constant. null leaves a field out; a field not named gets its quantity's default.
    """

    name: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    interval_seconds: int | Unset = UNSET
    extend_hours: int | Unset = UNSET
    behaviours: SimulationBehaviours | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        enabled = self.enabled

        interval_seconds = self.interval_seconds

        extend_hours = self.extend_hours

        behaviours: dict[str, Any] | Unset = UNSET
        if not isinstance(self.behaviours, Unset):
            behaviours = self.behaviours.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if interval_seconds is not UNSET:
            field_dict["intervalSeconds"] = interval_seconds
        if extend_hours is not UNSET:
            field_dict["extendHours"] = extend_hours
        if behaviours is not UNSET:
            field_dict["behaviours"] = behaviours

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.simulation_behaviours import SimulationBehaviours  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        enabled = d.pop("enabled", UNSET)

        interval_seconds = d.pop("intervalSeconds", UNSET)

        extend_hours = d.pop("extendHours", UNSET)

        _behaviours = d.pop("behaviours", UNSET)
        behaviours: SimulationBehaviours | Unset
        if isinstance(_behaviours, Unset):
            behaviours = UNSET
        else:
            behaviours = SimulationBehaviours.from_dict(_behaviours)

        update_simulation_request = cls(
            name=name,
            enabled=enabled,
            interval_seconds=interval_seconds,
            extend_hours=extend_hours,
            behaviours=behaviours,
        )

        update_simulation_request.additional_properties = d
        return update_simulation_request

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
