from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.preview_simulation_behaviours_request_preset import (
    PreviewSimulationBehavioursRequestPreset,
    check_preview_simulation_behaviours_request_preset,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.preview_simulation_behaviours_request_field import (
        PreviewSimulationBehavioursRequestField,
    )
    from ..models.preview_simulation_behaviours_request_occupancy import (
        PreviewSimulationBehavioursRequestOccupancy,
    )
    from ..models.simulation_behaviours import SimulationBehaviours


T = TypeVar("T", bound="PreviewSimulationBehavioursRequest")


@_attrs_define
class PreviewSimulationBehavioursRequest:
    """Exactly one of `deviceTypeId`, `preset` or `fields`.

    Attributes:
        device_type_id (UUID | Unset): Simulate a device type the organization can use.
        preset (PreviewSimulationBehavioursRequestPreset | Unset):
        fields (list[PreviewSimulationBehavioursRequestField] | Unset): Your own fields; a quantity's canonical unit
            when none is given.
        occupancy (PreviewSimulationBehavioursRequestOccupancy | Unset): With `fields`: which one means occupied.
        behaviours (SimulationBehaviours | Unset): Per field, in the field's own unit: occupancy (a parking day), toggle
            (events per busy hour), daily (min to max, peaking at peakHour or following the working day), walk (bounded
            random walk), counter (only goes up, perHour in a busy hour), drain (from start, perDay lower, never under
            floor), constant. null leaves a field out; a field not named gets its quantity's default.
    """

    device_type_id: UUID | Unset = UNSET
    preset: PreviewSimulationBehavioursRequestPreset | Unset = UNSET
    fields: list[PreviewSimulationBehavioursRequestField] | Unset = UNSET
    occupancy: PreviewSimulationBehavioursRequestOccupancy | Unset = UNSET
    behaviours: SimulationBehaviours | Unset = UNSET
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.preview_simulation_behaviours_request_field import (
            PreviewSimulationBehavioursRequestField,  # noqa: PLC0415
        )
        from ..models.preview_simulation_behaviours_request_occupancy import (
            PreviewSimulationBehavioursRequestOccupancy,  # noqa: PLC0415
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
        preset: PreviewSimulationBehavioursRequestPreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = check_preview_simulation_behaviours_request_preset(_preset)

        _fields = d.pop("fields", UNSET)
        fields: list[PreviewSimulationBehavioursRequestField] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = PreviewSimulationBehavioursRequestField.from_dict(
                    fields_item_data
                )

                fields.append(fields_item)

        _occupancy = d.pop("occupancy", UNSET)
        occupancy: PreviewSimulationBehavioursRequestOccupancy | Unset
        if isinstance(_occupancy, Unset):
            occupancy = UNSET
        else:
            occupancy = PreviewSimulationBehavioursRequestOccupancy.from_dict(
                _occupancy
            )

        _behaviours = d.pop("behaviours", UNSET)
        behaviours: SimulationBehaviours | Unset
        if isinstance(_behaviours, Unset):
            behaviours = UNSET
        else:
            behaviours = SimulationBehaviours.from_dict(_behaviours)

        preview_simulation_behaviours_request = cls(
            device_type_id=device_type_id,
            preset=preset,
            fields=fields,
            occupancy=occupancy,
            behaviours=behaviours,
        )

        preview_simulation_behaviours_request.additional_properties = d
        return preview_simulation_behaviours_request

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
