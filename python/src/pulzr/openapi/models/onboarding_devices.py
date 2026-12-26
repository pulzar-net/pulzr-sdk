from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_device_input import OnboardingDeviceInput


T = TypeVar("T", bound="OnboardingDevices")


@_attrs_define
class OnboardingDevices:
    """
    Attributes:
        devices (list[OnboardingDeviceInput] | Unset):
        qr (list[str] | Unset):
        csv (str | Unset):
        label_photo (str | Unset):
        application (str | Unset): Application id to register into.
        dry_run (bool | Unset):
    """

    devices: list[OnboardingDeviceInput] | Unset = UNSET
    qr: list[str] | Unset = UNSET
    csv: str | Unset = UNSET
    label_photo: str | Unset = UNSET
    application: str | Unset = UNSET
    dry_run: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        devices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = []
            for devices_item_data in self.devices:
                devices_item = devices_item_data.to_dict()
                devices.append(devices_item)

        qr: list[str] | Unset = UNSET
        if not isinstance(self.qr, Unset):
            qr = self.qr

        csv = self.csv

        label_photo = self.label_photo

        application = self.application

        dry_run = self.dry_run

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if devices is not UNSET:
            field_dict["devices"] = devices
        if qr is not UNSET:
            field_dict["qr"] = qr
        if csv is not UNSET:
            field_dict["csv"] = csv
        if label_photo is not UNSET:
            field_dict["labelPhoto"] = label_photo
        if application is not UNSET:
            field_dict["application"] = application
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_device_input import OnboardingDeviceInput  # noqa: PLC0415

        d = dict(src_dict)
        _devices = d.pop("devices", UNSET)
        devices: list[OnboardingDeviceInput] | Unset = UNSET
        if _devices is not UNSET:
            devices = []
            for devices_item_data in _devices:
                devices_item = OnboardingDeviceInput.from_dict(devices_item_data)

                devices.append(devices_item)

        qr = cast(list[str], d.pop("qr", UNSET))

        csv = d.pop("csv", UNSET)

        label_photo = d.pop("labelPhoto", UNSET)

        application = d.pop("application", UNSET)

        dry_run = d.pop("dryRun", UNSET)

        onboarding_devices = cls(
            devices=devices,
            qr=qr,
            csv=csv,
            label_photo=label_photo,
            application=application,
            dry_run=dry_run,
        )

        onboarding_devices.additional_properties = d
        return onboarding_devices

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
