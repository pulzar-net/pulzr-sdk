from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BleEmit")


@_attrs_define
class BleEmit:
    """When a BLE advertisement becomes an uplink.

    Attributes:
        on (list[str] | Unset): Fields whose change emits an uplink.
        heartbeat_seconds (int | Unset):  Default: 900.
    """

    on: list[str] | Unset = UNSET
    heartbeat_seconds: int | Unset = 900
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        on: list[str] | Unset = UNSET
        if not isinstance(self.on, Unset):
            on = self.on

        heartbeat_seconds = self.heartbeat_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if on is not UNSET:
            field_dict["on"] = on
        if heartbeat_seconds is not UNSET:
            field_dict["heartbeatSeconds"] = heartbeat_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        on = cast(list[str], d.pop("on", UNSET))

        heartbeat_seconds = d.pop("heartbeatSeconds", UNSET)

        ble_emit = cls(
            on=on,
            heartbeat_seconds=heartbeat_seconds,
        )

        ble_emit.additional_properties = d
        return ble_emit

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
