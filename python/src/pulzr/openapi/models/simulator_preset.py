from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.simulation_behaviours import SimulationBehaviours
    from ..models.simulator_preset_fields_item import SimulatorPresetFieldsItem


T = TypeVar("T", bound="SimulatorPreset")


@_attrs_define
class SimulatorPreset:
    """
    Attributes:
        preset (str | Unset):
        label (str | Unset):
        description (str | Unset):
        fields (list[SimulatorPresetFieldsItem] | Unset):
        behaviours (SimulationBehaviours | Unset): Per field, in the field's own unit: occupancy (a parking day), toggle
            (events per busy hour), daily (min to max, peaking at peakHour or following the working day), walk (bounded
            random walk), counter (only goes up, perHour in a busy hour), drain (from start, perDay lower, never under
            floor), constant. null leaves a field out; a field not named gets its quantity's default.
    """

    preset: str | Unset = UNSET
    label: str | Unset = UNSET
    description: str | Unset = UNSET
    fields: list[SimulatorPresetFieldsItem] | Unset = UNSET
    behaviours: SimulationBehaviours | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        preset = self.preset

        label = self.label

        description = self.description

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        behaviours: dict[str, Any] | Unset = UNSET
        if not isinstance(self.behaviours, Unset):
            behaviours = self.behaviours.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if preset is not UNSET:
            field_dict["preset"] = preset
        if label is not UNSET:
            field_dict["label"] = label
        if description is not UNSET:
            field_dict["description"] = description
        if fields is not UNSET:
            field_dict["fields"] = fields
        if behaviours is not UNSET:
            field_dict["behaviours"] = behaviours

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.simulation_behaviours import SimulationBehaviours  # noqa: PLC0415
        from ..models.simulator_preset_fields_item import SimulatorPresetFieldsItem  # noqa: PLC0415

        d = dict(src_dict)
        preset = d.pop("preset", UNSET)

        label = d.pop("label", UNSET)

        description = d.pop("description", UNSET)

        _fields = d.pop("fields", UNSET)
        fields: list[SimulatorPresetFieldsItem] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = SimulatorPresetFieldsItem.from_dict(fields_item_data)

                fields.append(fields_item)

        _behaviours = d.pop("behaviours", UNSET)
        behaviours: SimulationBehaviours | Unset
        if isinstance(_behaviours, Unset):
            behaviours = UNSET
        else:
            behaviours = SimulationBehaviours.from_dict(_behaviours)

        simulator_preset = cls(
            preset=preset,
            label=label,
            description=description,
            fields=fields,
            behaviours=behaviours,
        )

        simulator_preset.additional_properties = d
        return simulator_preset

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
