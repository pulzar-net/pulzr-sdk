from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.firmware_signing_key_type import (
    FirmwareSigningKeyType,
    check_firmware_signing_key_type,
)

T = TypeVar("T", bound="FirmwareSigningKey")


@_attrs_define
class FirmwareSigningKey:
    """A public key an IP device type trusts for its firmware images (device protocol section 9).

    Attributes:
        keyhash (str): MCUboot's KEYHASH for the key, the hash its images name.
        type_ (FirmwareSigningKeyType):
        pem (str): The public key, PEM SubjectPublicKeyInfo.
    """

    keyhash: str
    type_: FirmwareSigningKeyType
    pem: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        keyhash = self.keyhash

        type_: str = self.type_

        pem = self.pem

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "keyhash": keyhash,
                "type": type_,
                "pem": pem,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        keyhash = d.pop("keyhash")

        type_ = check_firmware_signing_key_type(d.pop("type"))

        pem = d.pop("pem")

        firmware_signing_key = cls(
            keyhash=keyhash,
            type_=type_,
            pem=pem,
        )

        firmware_signing_key.additional_properties = d
        return firmware_signing_key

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
