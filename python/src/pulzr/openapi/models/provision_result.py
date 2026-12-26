from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProvisionResult")


@_attrs_define
class ProvisionResult:
    """
    Attributes:
        device_id (str): The DevEUI.
        application_id (UUID):
        created (bool): False when an existing device was updated.
        dev_eui (str | Unset): Bluetooth only; same as `deviceId`.
        mac (str | Unset): Bluetooth only.
        device_profile_id (str | Unset): LoRaWAN only.
        device_type_id (str | Unset): Bluetooth only.
    """

    device_id: str
    application_id: UUID
    created: bool
    dev_eui: str | Unset = UNSET
    mac: str | Unset = UNSET
    device_profile_id: str | Unset = UNSET
    device_type_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_id = self.device_id

        application_id = str(self.application_id)

        created = self.created

        dev_eui = self.dev_eui

        mac = self.mac

        device_profile_id = self.device_profile_id

        device_type_id = self.device_type_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deviceId": device_id,
                "applicationId": application_id,
                "created": created,
            }
        )
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if mac is not UNSET:
            field_dict["mac"] = mac
        if device_profile_id is not UNSET:
            field_dict["deviceProfileId"] = device_profile_id
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device_id = d.pop("deviceId")

        application_id = UUID(d.pop("applicationId"))

        created = d.pop("created")

        dev_eui = d.pop("devEui", UNSET)

        mac = d.pop("mac", UNSET)

        device_profile_id = d.pop("deviceProfileId", UNSET)

        device_type_id = d.pop("deviceTypeId", UNSET)

        provision_result = cls(
            device_id=device_id,
            application_id=application_id,
            created=created,
            dev_eui=dev_eui,
            mac=mac,
            device_profile_id=device_profile_id,
            device_type_id=device_type_id,
        )

        provision_result.additional_properties = d
        return provision_result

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
