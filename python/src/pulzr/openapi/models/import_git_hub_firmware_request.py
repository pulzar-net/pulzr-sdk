from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.import_git_hub_firmware_request_kind import (
    ImportGitHubFirmwareRequestKind,
    check_import_git_hub_firmware_request_kind,
)

T = TypeVar("T", bound="ImportGitHubFirmwareRequest")


@_attrs_define
class ImportGitHubFirmwareRequest:
    """
    Attributes:
        device_type_id (str):
        kind (ImportGitHubFirmwareRequestKind):
        id (str):
    """

    device_type_id: str
    kind: ImportGitHubFirmwareRequestKind
    id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_type_id = self.device_type_id

        kind: str = self.kind

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deviceTypeId": device_type_id,
                "kind": kind,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device_type_id = d.pop("deviceTypeId")

        kind = check_import_git_hub_firmware_request_kind(d.pop("kind"))

        id = d.pop("id")

        import_git_hub_firmware_request = cls(
            device_type_id=device_type_id,
            kind=kind,
            id=id,
        )

        import_git_hub_firmware_request.additional_properties = d
        return import_git_hub_firmware_request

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
