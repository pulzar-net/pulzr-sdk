from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ClaimDeviceResponse")


@_attrs_define
class ClaimDeviceResponse:
    """
    Attributes:
        dev_eui (str | Unset):
        name (str | Unset):
        application_id (str | Unset):
        device_profile_id (str | Unset):
        created (bool | Unset):
        keys_rotated (bool | Unset): Whether whoever released the device said its AppKey was changed. False for a
            released device means its last holder still has the key.
        released (bool | Unset): The device was released by an organization that held it, rather than imported by its
            supplier.
    """

    dev_eui: str | Unset = UNSET
    name: str | Unset = UNSET
    application_id: str | Unset = UNSET
    device_profile_id: str | Unset = UNSET
    created: bool | Unset = UNSET
    keys_rotated: bool | Unset = UNSET
    released: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name = self.name

        application_id = self.application_id

        device_profile_id = self.device_profile_id

        created = self.created

        keys_rotated = self.keys_rotated

        released = self.released

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if name is not UNSET:
            field_dict["name"] = name
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if device_profile_id is not UNSET:
            field_dict["deviceProfileId"] = device_profile_id
        if created is not UNSET:
            field_dict["created"] = created
        if keys_rotated is not UNSET:
            field_dict["keysRotated"] = keys_rotated
        if released is not UNSET:
            field_dict["released"] = released

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        name = d.pop("name", UNSET)

        application_id = d.pop("applicationId", UNSET)

        device_profile_id = d.pop("deviceProfileId", UNSET)

        created = d.pop("created", UNSET)

        keys_rotated = d.pop("keysRotated", UNSET)

        released = d.pop("released", UNSET)

        claim_device_response = cls(
            dev_eui=dev_eui,
            name=name,
            application_id=application_id,
            device_profile_id=device_profile_id,
            created=created,
            keys_rotated=keys_rotated,
            released=released,
        )

        claim_device_response.additional_properties = d
        return claim_device_response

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
