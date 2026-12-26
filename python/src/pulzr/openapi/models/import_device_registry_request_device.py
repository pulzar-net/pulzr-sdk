from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ImportDeviceRegistryRequestDevice")


@_attrs_define
class ImportDeviceRegistryRequestDevice:
    """
    Attributes:
        dev_eui (str | Unset):
        join_eui (str | Unset):
        app_key (str | Unset):
        claim_code (str | Unset):
        serial (str | Unset):
        name (str | Unset):
    """

    dev_eui: str | Unset = UNSET
    join_eui: str | Unset = UNSET
    app_key: str | Unset = UNSET
    claim_code: str | Unset = UNSET
    serial: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        join_eui = self.join_eui

        app_key = self.app_key

        claim_code = self.claim_code

        serial = self.serial

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if join_eui is not UNSET:
            field_dict["joinEui"] = join_eui
        if app_key is not UNSET:
            field_dict["appKey"] = app_key
        if claim_code is not UNSET:
            field_dict["claimCode"] = claim_code
        if serial is not UNSET:
            field_dict["serial"] = serial
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        join_eui = d.pop("joinEui", UNSET)

        app_key = d.pop("appKey", UNSET)

        claim_code = d.pop("claimCode", UNSET)

        serial = d.pop("serial", UNSET)

        name = d.pop("name", UNSET)

        import_device_registry_request_device = cls(
            dev_eui=dev_eui,
            join_eui=join_eui,
            app_key=app_key,
            claim_code=claim_code,
            serial=serial,
            name=name,
        )

        import_device_registry_request_device.additional_properties = d
        return import_device_registry_request_device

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
