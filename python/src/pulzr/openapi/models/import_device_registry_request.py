from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.import_device_registry_request_device import (
        ImportDeviceRegistryRequestDevice,
    )


T = TypeVar("T", bound="ImportDeviceRegistryRequest")


@_attrs_define
class ImportDeviceRegistryRequest:
    """
    Attributes:
        devices (list[ImportDeviceRegistryRequestDevice] | Unset):
        csv (str | Unset):
        device_type (UUID | Unset):
        profile_id (str | Unset): TR005 ProfileID, VendorID + ModelID, 8 hex characters.
        valid_days (int | Unset):
    """

    devices: list[ImportDeviceRegistryRequestDevice] | Unset = UNSET
    csv: str | Unset = UNSET
    device_type: UUID | Unset = UNSET
    profile_id: str | Unset = UNSET
    valid_days: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        devices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = []
            for devices_item_data in self.devices:
                devices_item = devices_item_data.to_dict()
                devices.append(devices_item)

        csv = self.csv

        device_type: str | Unset = UNSET
        if not isinstance(self.device_type, Unset):
            device_type = str(self.device_type)

        profile_id = self.profile_id

        valid_days = self.valid_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if devices is not UNSET:
            field_dict["devices"] = devices
        if csv is not UNSET:
            field_dict["csv"] = csv
        if device_type is not UNSET:
            field_dict["deviceType"] = device_type
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id
        if valid_days is not UNSET:
            field_dict["validDays"] = valid_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_device_registry_request_device import (
            ImportDeviceRegistryRequestDevice,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _devices = d.pop("devices", UNSET)
        devices: list[ImportDeviceRegistryRequestDevice] | Unset = UNSET
        if _devices is not UNSET:
            devices = []
            for devices_item_data in _devices:
                devices_item = ImportDeviceRegistryRequestDevice.from_dict(
                    devices_item_data
                )

                devices.append(devices_item)

        csv = d.pop("csv", UNSET)

        _device_type = d.pop("deviceType", UNSET)
        device_type: UUID | Unset
        if isinstance(_device_type, Unset):
            device_type = UNSET
        else:
            device_type = UUID(_device_type)

        profile_id = d.pop("profileId", UNSET)

        valid_days = d.pop("validDays", UNSET)

        import_device_registry_request = cls(
            devices=devices,
            csv=csv,
            device_type=device_type,
            profile_id=profile_id,
            valid_days=valid_days,
        )

        import_device_registry_request.additional_properties = d
        return import_device_registry_request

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
