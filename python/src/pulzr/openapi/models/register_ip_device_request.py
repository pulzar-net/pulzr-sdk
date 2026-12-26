from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RegisterIpDeviceRequest")


@_attrs_define
class RegisterIpDeviceRequest:
    """
    Attributes:
        device_type (str): An IP device type's id, or "Vendor Model".
        application (str | Unset): Application id or name. The org's default application when absent.
        application_id (UUID | Unset):
        name (str | Unset):
    """

    device_type: str
    application: str | Unset = UNSET
    application_id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_type = self.device_type

        application = self.application

        application_id: str | Unset = UNSET
        if not isinstance(self.application_id, Unset):
            application_id = str(self.application_id)

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deviceType": device_type,
            }
        )
        if application is not UNSET:
            field_dict["application"] = application
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device_type = d.pop("deviceType")

        application = d.pop("application", UNSET)

        _application_id = d.pop("applicationId", UNSET)
        application_id: UUID | Unset
        if isinstance(_application_id, Unset):
            application_id = UNSET
        else:
            application_id = UUID(_application_id)

        name = d.pop("name", UNSET)

        register_ip_device_request = cls(
            device_type=device_type,
            application=application,
            application_id=application_id,
            name=name,
        )

        register_ip_device_request.additional_properties = d
        return register_ip_device_request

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
