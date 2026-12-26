from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetDeviceProfileCapabilitiesResponseClassB")


@_attrs_define
class SetDeviceProfileCapabilitiesResponseClassB:
    """
    Attributes:
        enabled (bool | Unset):
        ping_slot_periodicity (int | Unset):
        timeout (int | Unset):
    """

    enabled: bool | Unset = UNSET
    ping_slot_periodicity: int | Unset = UNSET
    timeout: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        ping_slot_periodicity = self.ping_slot_periodicity

        timeout = self.timeout

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if ping_slot_periodicity is not UNSET:
            field_dict["pingSlotPeriodicity"] = ping_slot_periodicity
        if timeout is not UNSET:
            field_dict["timeout"] = timeout

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        ping_slot_periodicity = d.pop("pingSlotPeriodicity", UNSET)

        timeout = d.pop("timeout", UNSET)

        set_device_profile_capabilities_response_class_b = cls(
            enabled=enabled,
            ping_slot_periodicity=ping_slot_periodicity,
            timeout=timeout,
        )

        set_device_profile_capabilities_response_class_b.additional_properties = d
        return set_device_profile_capabilities_response_class_b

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
