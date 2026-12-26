from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_simulator_presets_response_limits import (
        ListSimulatorPresetsResponseLimits,
    )
    from ..models.list_simulator_presets_response_quantities_item import (
        ListSimulatorPresetsResponseQuantitiesItem,
    )
    from ..models.simulator_preset import SimulatorPreset


T = TypeVar("T", bound="ListSimulatorPresetsResponse")


@_attrs_define
class ListSimulatorPresetsResponse:
    """
    Attributes:
        result (list[SimulatorPreset]):
        kinds (list[str] | Unset):
        quantities (list[ListSimulatorPresetsResponseQuantitiesItem] | Unset):
        limits (ListSimulatorPresetsResponseLimits | Unset):
    """

    result: list[SimulatorPreset]
    kinds: list[str] | Unset = UNSET
    quantities: list[ListSimulatorPresetsResponseQuantitiesItem] | Unset = UNSET
    limits: ListSimulatorPresetsResponseLimits | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        kinds: list[str] | Unset = UNSET
        if not isinstance(self.kinds, Unset):
            kinds = self.kinds

        quantities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quantities, Unset):
            quantities = []
            for quantities_item_data in self.quantities:
                quantities_item = quantities_item_data.to_dict()
                quantities.append(quantities_item)

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
            }
        )
        if kinds is not UNSET:
            field_dict["kinds"] = kinds
        if quantities is not UNSET:
            field_dict["quantities"] = quantities
        if limits is not UNSET:
            field_dict["limits"] = limits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_simulator_presets_response_limits import (
            ListSimulatorPresetsResponseLimits,  # noqa: PLC0415
        )
        from ..models.list_simulator_presets_response_quantities_item import (
            ListSimulatorPresetsResponseQuantitiesItem,  # noqa: PLC0415
        )
        from ..models.simulator_preset import SimulatorPreset  # noqa: PLC0415

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = SimulatorPreset.from_dict(result_item_data)

            result.append(result_item)

        kinds = cast(list[str], d.pop("kinds", UNSET))

        _quantities = d.pop("quantities", UNSET)
        quantities: list[ListSimulatorPresetsResponseQuantitiesItem] | Unset = UNSET
        if _quantities is not UNSET:
            quantities = []
            for quantities_item_data in _quantities:
                quantities_item = ListSimulatorPresetsResponseQuantitiesItem.from_dict(
                    quantities_item_data
                )

                quantities.append(quantities_item)

        _limits = d.pop("limits", UNSET)
        limits: ListSimulatorPresetsResponseLimits | Unset
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = ListSimulatorPresetsResponseLimits.from_dict(_limits)

        list_simulator_presets_response = cls(
            result=result,
            kinds=kinds,
            quantities=quantities,
            limits=limits,
        )

        list_simulator_presets_response.additional_properties = d
        return list_simulator_presets_response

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
