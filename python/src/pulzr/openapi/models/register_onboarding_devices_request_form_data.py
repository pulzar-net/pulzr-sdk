from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.register_onboarding_devices_request_form_data_dry_run import (
    RegisterOnboardingDevicesRequestFormDataDryRun,
    check_register_onboarding_devices_request_form_data_dry_run,
)
from ..types import UNSET, File, FileTypes, Unset

T = TypeVar("T", bound="RegisterOnboardingDevicesRequestFormData")


@_attrs_define
class RegisterOnboardingDevicesRequestFormData:
    """
    Attributes:
        label_photo (File | Unset):
        csv (str | Unset):
        application (str | Unset):
        dry_run (RegisterOnboardingDevicesRequestFormDataDryRun | Unset):
    """

    label_photo: File | Unset = UNSET
    csv: str | Unset = UNSET
    application: str | Unset = UNSET
    dry_run: RegisterOnboardingDevicesRequestFormDataDryRun | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label_photo: FileTypes | Unset = UNSET
        if not isinstance(self.label_photo, Unset):
            label_photo = self.label_photo.to_tuple()

        csv = self.csv

        application = self.application

        dry_run: str | Unset = UNSET
        if not isinstance(self.dry_run, Unset):
            dry_run = self.dry_run

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if label_photo is not UNSET:
            field_dict["labelPhoto"] = label_photo
        if csv is not UNSET:
            field_dict["csv"] = csv
        if application is not UNSET:
            field_dict["application"] = application
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.label_photo, Unset):
            files.append(("labelPhoto", self.label_photo.to_tuple()))

        if not isinstance(self.csv, Unset):
            files.append(("csv", (None, str(self.csv).encode(), "text/plain")))

        if not isinstance(self.application, Unset):
            files.append(
                ("application", (None, str(self.application).encode(), "text/plain"))
            )

        if not isinstance(self.dry_run, Unset):
            files.append(("dryRun", (None, str(self.dry_run).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _label_photo = d.pop("labelPhoto", UNSET)
        label_photo: File | Unset
        if isinstance(_label_photo, Unset):
            label_photo = UNSET
        else:
            label_photo = File(payload=BytesIO(_label_photo))

        csv = d.pop("csv", UNSET)

        application = d.pop("application", UNSET)

        _dry_run = d.pop("dryRun", UNSET)
        dry_run: RegisterOnboardingDevicesRequestFormDataDryRun | Unset
        if isinstance(_dry_run, Unset):
            dry_run = UNSET
        else:
            dry_run = check_register_onboarding_devices_request_form_data_dry_run(
                _dry_run
            )

        register_onboarding_devices_request_form_data = cls(
            label_photo=label_photo,
            csv=csv,
            application=application,
            dry_run=dry_run,
        )

        register_onboarding_devices_request_form_data.additional_properties = d
        return register_onboarding_devices_request_form_data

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
