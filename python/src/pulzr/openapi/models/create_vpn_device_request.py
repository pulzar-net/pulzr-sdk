from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_vpn_device_request_key_origin import (
    CreateVpnDeviceRequestKeyOrigin,
    check_create_vpn_device_request_key_origin,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateVpnDeviceRequest")


@_attrs_define
class CreateVpnDeviceRequest:
    """
    Attributes:
        name (str):
        owner_id (None | str | Unset): A member's id. Defaults to the caller.
        expires_at (datetime.datetime | None | Unset): After this the hub drops the device, within five minutes.
        public_key (str | Unset): Base64, 44 characters. Omit to have a keypair made.
        key_origin (CreateVpnDeviceRequestKeyOrigin | Unset):
    """

    name: str
    owner_id: None | str | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    public_key: str | Unset = UNSET
    key_origin: CreateVpnDeviceRequestKeyOrigin | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        owner_id: None | str | Unset
        if isinstance(self.owner_id, Unset):
            owner_id = UNSET
        else:
            owner_id = self.owner_id

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        public_key = self.public_key

        key_origin: str | Unset = UNSET
        if not isinstance(self.key_origin, Unset):
            key_origin = self.key_origin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if public_key is not UNSET:
            field_dict["publicKey"] = public_key
        if key_origin is not UNSET:
            field_dict["keyOrigin"] = key_origin

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_owner_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_id = _parse_owner_id(d.pop("ownerId", UNSET))

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))

        public_key = d.pop("publicKey", UNSET)

        _key_origin = d.pop("keyOrigin", UNSET)
        key_origin: CreateVpnDeviceRequestKeyOrigin | Unset
        if isinstance(_key_origin, Unset):
            key_origin = UNSET
        else:
            key_origin = check_create_vpn_device_request_key_origin(_key_origin)

        create_vpn_device_request = cls(
            name=name,
            owner_id=owner_id,
            expires_at=expires_at,
            public_key=public_key,
            key_origin=key_origin,
        )

        create_vpn_device_request.additional_properties = d
        return create_vpn_device_request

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
