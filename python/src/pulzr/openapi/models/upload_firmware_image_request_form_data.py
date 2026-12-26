from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="UploadFirmwareImageRequestFormData")


@_attrs_define
class UploadFirmwareImageRequestFormData:
    """
    Attributes:
        file (str):
        name (str):
        device_type_id (str):
        version (str | Unset):
        firmware_json (str | Unset): An IP image's firmware.json, as text or a file.
    """

    file: str
    name: str
    device_type_id: str
    version: str | Unset = UNSET
    firmware_json: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file

        name = self.name

        device_type_id = self.device_type_id

        version = self.version

        firmware_json = self.firmware_json

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file": file,
                "name": name,
                "deviceTypeId": device_type_id,
            }
        )
        if version is not UNSET:
            field_dict["version"] = version
        if firmware_json is not UNSET:
            field_dict["firmwareJson"] = firmware_json

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", (None, str(self.file).encode(), "text/plain")))

        files.append(("name", (None, str(self.name).encode(), "text/plain")))

        files.append(
            ("deviceTypeId", (None, str(self.device_type_id).encode(), "text/plain"))
        )

        if not isinstance(self.version, Unset):
            files.append(("version", (None, str(self.version).encode(), "text/plain")))

        if not isinstance(self.firmware_json, Unset):
            files.append(
                ("firmwareJson", (None, str(self.firmware_json).encode(), "text/plain"))
            )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = d.pop("file")

        name = d.pop("name")

        device_type_id = d.pop("deviceTypeId")

        version = d.pop("version", UNSET)

        firmware_json = d.pop("firmwareJson", UNSET)

        upload_firmware_image_request_form_data = cls(
            file=file,
            name=name,
            device_type_id=device_type_id,
            version=version,
            firmware_json=firmware_json,
        )

        upload_firmware_image_request_form_data.additional_properties = d
        return upload_firmware_image_request_form_data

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
