from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rotate_vpn_device_request_key_origin import (
    RotateVpnDeviceRequestKeyOrigin,
    check_rotate_vpn_device_request_key_origin,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RotateVpnDeviceRequest")


@_attrs_define
class RotateVpnDeviceRequest:
    """
    Attributes:
        public_key (str | Unset):
        key_origin (RotateVpnDeviceRequestKeyOrigin | Unset):
    """

    public_key: str | Unset = UNSET
    key_origin: RotateVpnDeviceRequestKeyOrigin | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_key = self.public_key

        key_origin: str | Unset = UNSET
        if not isinstance(self.key_origin, Unset):
            key_origin = self.key_origin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if public_key is not UNSET:
            field_dict["publicKey"] = public_key
        if key_origin is not UNSET:
            field_dict["keyOrigin"] = key_origin

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        public_key = d.pop("publicKey", UNSET)

        _key_origin = d.pop("keyOrigin", UNSET)
        key_origin: RotateVpnDeviceRequestKeyOrigin | Unset
        if isinstance(_key_origin, Unset):
            key_origin = UNSET
        else:
            key_origin = check_rotate_vpn_device_request_key_origin(_key_origin)

        rotate_vpn_device_request = cls(
            public_key=public_key,
            key_origin=key_origin,
        )

        rotate_vpn_device_request.additional_properties = d
        return rotate_vpn_device_request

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
