from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.set_device_profile_capabilities_response_firmware_update_clock_sync import (
        SetDeviceProfileCapabilitiesResponseFirmwareUpdateClockSync,
    )
    from ..models.set_device_profile_capabilities_response_firmware_update_fragmentation import (
        SetDeviceProfileCapabilitiesResponseFirmwareUpdateFragmentation,
    )
    from ..models.set_device_profile_capabilities_response_firmware_update_multicast_setup import (
        SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetup,
    )


T = TypeVar("T", bound="SetDeviceProfileCapabilitiesResponseFirmwareUpdate")


@_attrs_define
class SetDeviceProfileCapabilitiesResponseFirmwareUpdate:
    """Null when the LNS predates v4.12.

    Attributes:
        clock_sync (SetDeviceProfileCapabilitiesResponseFirmwareUpdateClockSync | Unset):
        fragmentation (SetDeviceProfileCapabilitiesResponseFirmwareUpdateFragmentation | Unset):
        multicast_setup (SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetup | Unset):
    """

    clock_sync: SetDeviceProfileCapabilitiesResponseFirmwareUpdateClockSync | Unset = (
        UNSET
    )
    fragmentation: (
        SetDeviceProfileCapabilitiesResponseFirmwareUpdateFragmentation | Unset
    ) = UNSET
    multicast_setup: (
        SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetup | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        clock_sync: dict[str, Any] | Unset = UNSET
        if not isinstance(self.clock_sync, Unset):
            clock_sync = self.clock_sync.to_dict()

        fragmentation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fragmentation, Unset):
            fragmentation = self.fragmentation.to_dict()

        multicast_setup: dict[str, Any] | Unset = UNSET
        if not isinstance(self.multicast_setup, Unset):
            multicast_setup = self.multicast_setup.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if clock_sync is not UNSET:
            field_dict["clockSync"] = clock_sync
        if fragmentation is not UNSET:
            field_dict["fragmentation"] = fragmentation
        if multicast_setup is not UNSET:
            field_dict["multicastSetup"] = multicast_setup

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_device_profile_capabilities_response_firmware_update_clock_sync import (
            SetDeviceProfileCapabilitiesResponseFirmwareUpdateClockSync,  # noqa: PLC0415
        )
        from ..models.set_device_profile_capabilities_response_firmware_update_fragmentation import (
            SetDeviceProfileCapabilitiesResponseFirmwareUpdateFragmentation,  # noqa: PLC0415
        )
        from ..models.set_device_profile_capabilities_response_firmware_update_multicast_setup import (
            SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetup,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _clock_sync = d.pop("clockSync", UNSET)
        clock_sync: SetDeviceProfileCapabilitiesResponseFirmwareUpdateClockSync | Unset
        if isinstance(_clock_sync, Unset):
            clock_sync = UNSET
        else:
            clock_sync = (
                SetDeviceProfileCapabilitiesResponseFirmwareUpdateClockSync.from_dict(
                    _clock_sync
                )
            )

        _fragmentation = d.pop("fragmentation", UNSET)
        fragmentation: (
            SetDeviceProfileCapabilitiesResponseFirmwareUpdateFragmentation | Unset
        )
        if isinstance(_fragmentation, Unset):
            fragmentation = UNSET
        else:
            fragmentation = SetDeviceProfileCapabilitiesResponseFirmwareUpdateFragmentation.from_dict(
                _fragmentation
            )

        _multicast_setup = d.pop("multicastSetup", UNSET)
        multicast_setup: (
            SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetup | Unset
        )
        if isinstance(_multicast_setup, Unset):
            multicast_setup = UNSET
        else:
            multicast_setup = SetDeviceProfileCapabilitiesResponseFirmwareUpdateMulticastSetup.from_dict(
                _multicast_setup
            )

        set_device_profile_capabilities_response_firmware_update = cls(
            clock_sync=clock_sync,
            fragmentation=fragmentation,
            multicast_setup=multicast_setup,
        )

        set_device_profile_capabilities_response_firmware_update.additional_properties = d
        return set_device_profile_capabilities_response_firmware_update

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
