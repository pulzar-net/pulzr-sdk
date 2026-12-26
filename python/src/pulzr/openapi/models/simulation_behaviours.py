from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.simulation_behaviours_simulation_behaviours import (
        SimulationBehavioursSimulationBehaviours,
    )


T = TypeVar("T", bound="SimulationBehaviours")


@_attrs_define
class SimulationBehaviours:
    """Per field, in the field's own unit: occupancy (a parking day), toggle (events per busy hour), daily (min to max,
    peaking at peakHour or following the working day), walk (bounded random walk), counter (only goes up, perHour in a
    busy hour), drain (from start, perDay lower, never under floor), constant. null leaves a field out; a field not
    named gets its quantity's default.

    """

    additional_properties: dict[
        str, None | SimulationBehavioursSimulationBehaviours
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.simulation_behaviours_simulation_behaviours import (
            SimulationBehavioursSimulationBehaviours,  # noqa: PLC0415
        )

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(prop, SimulationBehavioursSimulationBehaviours):
                field_dict[prop_name] = prop.to_dict()
            else:
                field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.simulation_behaviours_simulation_behaviours import (
            SimulationBehavioursSimulationBehaviours,  # noqa: PLC0415
        )

        d = dict(src_dict)
        simulation_behaviours = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(
                data: object,
            ) -> None | SimulationBehavioursSimulationBehaviours:
                if data is None:
                    return data
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    additional_property_type_0 = (
                        SimulationBehavioursSimulationBehaviours.from_dict(data)
                    )

                    return additional_property_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                return cast(None | SimulationBehavioursSimulationBehaviours, data)

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        simulation_behaviours.additional_properties = additional_properties
        return simulation_behaviours

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> None | SimulationBehavioursSimulationBehaviours:
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: None | SimulationBehavioursSimulationBehaviours
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
