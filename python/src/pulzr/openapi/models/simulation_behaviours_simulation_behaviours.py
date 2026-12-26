from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.simulation_behaviours_simulation_behaviours_kind import (
    SimulationBehavioursSimulationBehavioursKind,
    check_simulation_behaviours_simulation_behaviours_kind,
)
from ..models.simulation_behaviours_simulation_behaviours_pattern import (
    SimulationBehavioursSimulationBehavioursPattern,
    check_simulation_behaviours_simulation_behaviours_pattern,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SimulationBehavioursSimulationBehaviours")


@_attrs_define
class SimulationBehavioursSimulationBehaviours:
    """
    Attributes:
        kind (SimulationBehavioursSimulationBehavioursKind):
        min_ (float | Unset):
        max_ (float | Unset):
        step (float | Unset):
        peak_hour (float | Unset):
        pattern (SimulationBehavioursSimulationBehavioursPattern | Unset):
        per_hour (float | Unset):
        start (float | Unset):
        per_day (float | Unset):
        floor (float | Unset):
        value (bool | float | Unset):
    """

    kind: SimulationBehavioursSimulationBehavioursKind
    min_: float | Unset = UNSET
    max_: float | Unset = UNSET
    step: float | Unset = UNSET
    peak_hour: float | Unset = UNSET
    pattern: SimulationBehavioursSimulationBehavioursPattern | Unset = UNSET
    per_hour: float | Unset = UNSET
    start: float | Unset = UNSET
    per_day: float | Unset = UNSET
    floor: float | Unset = UNSET
    value: bool | float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        min_ = self.min_

        max_ = self.max_

        step = self.step

        peak_hour = self.peak_hour

        pattern: str | Unset = UNSET
        if not isinstance(self.pattern, Unset):
            pattern = self.pattern

        per_hour = self.per_hour

        start = self.start

        per_day = self.per_day

        floor = self.floor

        value: bool | float | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
            }
        )
        if min_ is not UNSET:
            field_dict["min"] = min_
        if max_ is not UNSET:
            field_dict["max"] = max_
        if step is not UNSET:
            field_dict["step"] = step
        if peak_hour is not UNSET:
            field_dict["peakHour"] = peak_hour
        if pattern is not UNSET:
            field_dict["pattern"] = pattern
        if per_hour is not UNSET:
            field_dict["perHour"] = per_hour
        if start is not UNSET:
            field_dict["start"] = start
        if per_day is not UNSET:
            field_dict["perDay"] = per_day
        if floor is not UNSET:
            field_dict["floor"] = floor
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_simulation_behaviours_simulation_behaviours_kind(d.pop("kind"))

        min_ = d.pop("min", UNSET)

        max_ = d.pop("max", UNSET)

        step = d.pop("step", UNSET)

        peak_hour = d.pop("peakHour", UNSET)

        _pattern = d.pop("pattern", UNSET)
        pattern: SimulationBehavioursSimulationBehavioursPattern | Unset
        if isinstance(_pattern, Unset):
            pattern = UNSET
        else:
            pattern = check_simulation_behaviours_simulation_behaviours_pattern(
                _pattern
            )

        per_hour = d.pop("perHour", UNSET)

        start = d.pop("start", UNSET)

        per_day = d.pop("perDay", UNSET)

        floor = d.pop("floor", UNSET)

        def _parse_value(data: object) -> bool | float | Unset:
            if isinstance(data, Unset):
                return data
            return cast(bool | float | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        simulation_behaviours_simulation_behaviours = cls(
            kind=kind,
            min_=min_,
            max_=max_,
            step=step,
            peak_hour=peak_hour,
            pattern=pattern,
            per_hour=per_hour,
            start=start,
            per_day=per_day,
            floor=floor,
            value=value,
        )

        simulation_behaviours_simulation_behaviours.additional_properties = d
        return simulation_behaviours_simulation_behaviours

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
