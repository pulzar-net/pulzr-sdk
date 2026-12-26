from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.set_device_profile_capabilities_response_firmware_update_multicast_setup_version import (
    SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetupVersion,
    check_set_device_profile_capabilities_response_firmware_update_multicast_setup_version,
)
from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetup"
)


@_attrs_define
class SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetup:
    """
    Attributes:
        version (SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetupVersion | Unset):
        f_port (int | Unset):
    """

    version: (
        SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetupVersion | Unset
    ) = UNSET
    f_port: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version: str | Unset = UNSET
        if not isinstance(self.version, Unset):
            version = self.version

        f_port = self.f_port

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if version is not UNSET:
            field_dict["version"] = version
        if f_port is not UNSET:
            field_dict["fPort"] = f_port

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _version = d.pop("version", UNSET)
        version: (
            SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetupVersion
            | Unset
        )
        if isinstance(_version, Unset):
            version = UNSET
        else:
            version = check_set_device_profile_capabilities_response_firmware_update_multicast_setup_version(
                _version
            )

        f_port = d.pop("fPort", UNSET)

        set_device_profile_capabilities_response_firmware_update_multicast_setup = cls(
            version=version,
            f_port=f_port,
        )

        set_device_profile_capabilities_response_firmware_update_multicast_setup.additional_properties = d
        return set_device_profile_capabilities_response_firmware_update_multicast_setup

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
