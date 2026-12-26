from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_device_profile_response_firmware_update_clock_sync import (
        GetDeviceProfileResponseFirmwareUpdateClockSync,
    )
    from ..models.get_device_profile_response_firmware_update_fragmentation import (
        GetDeviceProfileResponseFirmwareUpdateFragmentation,
    )
    from ..models.get_device_profile_response_firmware_update_multicast_setup import (
        GetDeviceProfileResponseFirmwareUpdateMulticastSetup,
    )


T = TypeVar("T", bound="GetDeviceProfileResponseFirmwareUpdate")


@_attrs_define
class GetDeviceProfileResponseFirmwareUpdate:
    """Null when the LNS predates v4.12.

    Attributes:
        clock_sync (GetDeviceProfileResponseFirmwareUpdateClockSync | Unset):
        fragmentation (GetDeviceProfileResponseFirmwareUpdateFragmentation | Unset):
        multicast_setup (GetDeviceProfileResponseFirmwareUpdateMulticastSetup | Unset):
    """

    clock_sync: GetDeviceProfileResponseFirmwareUpdateClockSync | Unset = UNSET
    fragmentation: GetDeviceProfileResponseFirmwareUpdateFragmentation | Unset = UNSET
    multicast_setup: GetDeviceProfileResponseFirmwareUpdateMulticastSetup | Unset = (
        UNSET
    )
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
        from ..models.get_device_profile_response_firmware_update_clock_sync import (
            GetDeviceProfileResponseFirmwareUpdateClockSync,  # noqa: PLC0415
        )
        from ..models.get_device_profile_response_firmware_update_fragmentation import (
            GetDeviceProfileResponseFirmwareUpdateFragmentation,  # noqa: PLC0415
        )
        from ..models.get_device_profile_response_firmware_update_multicast_setup import (
            GetDeviceProfileResponseFirmwareUpdateMulticastSetup,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _clock_sync = d.pop("clockSync", UNSET)
        clock_sync: GetDeviceProfileResponseFirmwareUpdateClockSync | Unset
        if isinstance(_clock_sync, Unset):
            clock_sync = UNSET
        else:
            clock_sync = GetDeviceProfileResponseFirmwareUpdateClockSync.from_dict(
                _clock_sync
            )

        _fragmentation = d.pop("fragmentation", UNSET)
        fragmentation: GetDeviceProfileResponseFirmwareUpdateFragmentation | Unset
        if isinstance(_fragmentation, Unset):
            fragmentation = UNSET
        else:
            fragmentation = (
                GetDeviceProfileResponseFirmwareUpdateFragmentation.from_dict(
                    _fragmentation
                )
            )

        _multicast_setup = d.pop("multicastSetup", UNSET)
        multicast_setup: GetDeviceProfileResponseFirmwareUpdateMulticastSetup | Unset
        if isinstance(_multicast_setup, Unset):
            multicast_setup = UNSET
        else:
            multicast_setup = (
                GetDeviceProfileResponseFirmwareUpdateMulticastSetup.from_dict(
                    _multicast_setup
                )
            )

        get_device_profile_response_firmware_update = cls(
            clock_sync=clock_sync,
            fragmentation=fragmentation,
            multicast_setup=multicast_setup,
        )

        get_device_profile_response_firmware_update.additional_properties = d
        return get_device_profile_response_firmware_update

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
