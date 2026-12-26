from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListHeardBluetoothDevicesQuery")


@_attrs_define
class ListHeardBluetoothDevicesQuery:
    """
    Attributes:
        device_type (UUID | Unset):
        minutes (int | Unset):  Default: 15.
    """

    device_type: UUID | Unset = UNSET
    minutes: int | Unset = 15
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_type: str | Unset = UNSET
        if not isinstance(self.device_type, Unset):
            device_type = str(self.device_type)

        minutes = self.minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device_type is not UNSET:
            field_dict["deviceType"] = device_type
        if minutes is not UNSET:
            field_dict["minutes"] = minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _device_type = d.pop("deviceType", UNSET)
        device_type: UUID | Unset
        if isinstance(_device_type, Unset):
            device_type = UNSET
        else:
            device_type = UUID(_device_type)

        minutes = d.pop("minutes", UNSET)

        list_heard_bluetooth_devices_query = cls(
            device_type=device_type,
            minutes=minutes,
        )

        list_heard_bluetooth_devices_query.additional_properties = d
        return list_heard_bluetooth_devices_query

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
