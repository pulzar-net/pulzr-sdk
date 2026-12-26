from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ClaimDeviceRequest")


@_attrs_define
class ClaimDeviceRequest:
    """
    Attributes:
        qr (str | Unset):
        dev_eui (str | Unset):
        claim_code (str | Unset):
        application (str | Unset): Application id or name in this organization.
        device_profile (str | Unset): Device profile id or name in this organization.
        name (str | Unset):
    """

    qr: str | Unset = UNSET
    dev_eui: str | Unset = UNSET
    claim_code: str | Unset = UNSET
    application: str | Unset = UNSET
    device_profile: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        qr = self.qr

        dev_eui = self.dev_eui

        claim_code = self.claim_code

        application = self.application

        device_profile = self.device_profile

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if qr is not UNSET:
            field_dict["qr"] = qr
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if claim_code is not UNSET:
            field_dict["claimCode"] = claim_code
        if application is not UNSET:
            field_dict["application"] = application
        if device_profile is not UNSET:
            field_dict["deviceProfile"] = device_profile
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        qr = d.pop("qr", UNSET)

        dev_eui = d.pop("devEui", UNSET)

        claim_code = d.pop("claimCode", UNSET)

        application = d.pop("application", UNSET)

        device_profile = d.pop("deviceProfile", UNSET)

        name = d.pop("name", UNSET)

        claim_device_request = cls(
            qr=qr,
            dev_eui=dev_eui,
            claim_code=claim_code,
            application=application,
            device_profile=device_profile,
            name=name,
        )

        claim_device_request.additional_properties = d
        return claim_device_request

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
