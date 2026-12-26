from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.set_device_profile_capabilities_response_relay_role import (
    SetDeviceProfileCapabilitiesResponseRelayRole,
    check_set_device_profile_capabilities_response_relay_role,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetDeviceProfileCapabilitiesResponseRelay")


@_attrs_define
class SetDeviceProfileCapabilitiesResponseRelay:
    """
    Attributes:
        role (SetDeviceProfileCapabilitiesResponseRelayRole | Unset):
        relay_only (bool | Unset):
        enabled (bool | Unset):
    """

    role: SetDeviceProfileCapabilitiesResponseRelayRole | Unset = UNSET
    relay_only: bool | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role

        relay_only = self.relay_only

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if role is not UNSET:
            field_dict["role"] = role
        if relay_only is not UNSET:
            field_dict["relayOnly"] = relay_only
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _role = d.pop("role", UNSET)
        role: SetDeviceProfileCapabilitiesResponseRelayRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = check_set_device_profile_capabilities_response_relay_role(_role)

        relay_only = d.pop("relayOnly", UNSET)

        enabled = d.pop("enabled", UNSET)

        set_device_profile_capabilities_response_relay = cls(
            role=role,
            relay_only=relay_only,
            enabled=enabled,
        )

        set_device_profile_capabilities_response_relay.additional_properties = d
        return set_device_profile_capabilities_response_relay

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
