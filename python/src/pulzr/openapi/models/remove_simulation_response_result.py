from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RemoveSimulationResponseResult")


@_attrs_define
class RemoveSimulationResponseResult:
    """
    Attributes:
        id (str | Unset):
        removed (bool | Unset):
        devices (int | Unset):
    """

    id: str | Unset = UNSET
    removed: bool | Unset = UNSET
    devices: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        removed = self.removed

        devices = self.devices

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if removed is not UNSET:
            field_dict["removed"] = removed
        if devices is not UNSET:
            field_dict["devices"] = devices

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        removed = d.pop("removed", UNSET)

        devices = d.pop("devices", UNSET)

        remove_simulation_response_result = cls(
            id=id,
            removed=removed,
            devices=devices,
        )

        remove_simulation_response_result.additional_properties = d
        return remove_simulation_response_result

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
