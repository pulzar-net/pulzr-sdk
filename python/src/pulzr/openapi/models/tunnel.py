from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Tunnel")


@_attrs_define
class Tunnel:
    """
    Attributes:
        address (str | Unset):
        endpoint (str | Unset):
        hub_public_key (str | Unset):
        allowed_ips (list[str] | Unset):
        keepalive (int | Unset):
    """

    address: str | Unset = UNSET
    endpoint: str | Unset = UNSET
    hub_public_key: str | Unset = UNSET
    allowed_ips: list[str] | Unset = UNSET
    keepalive: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        endpoint = self.endpoint

        hub_public_key = self.hub_public_key

        allowed_ips: list[str] | Unset = UNSET
        if not isinstance(self.allowed_ips, Unset):
            allowed_ips = self.allowed_ips

        keepalive = self.keepalive

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if hub_public_key is not UNSET:
            field_dict["hubPublicKey"] = hub_public_key
        if allowed_ips is not UNSET:
            field_dict["allowedIps"] = allowed_ips
        if keepalive is not UNSET:
            field_dict["keepalive"] = keepalive

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address = d.pop("address", UNSET)

        endpoint = d.pop("endpoint", UNSET)

        hub_public_key = d.pop("hubPublicKey", UNSET)

        allowed_ips = cast(list[str], d.pop("allowedIps", UNSET))

        keepalive = d.pop("keepalive", UNSET)

        tunnel = cls(
            address=address,
            endpoint=endpoint,
            hub_public_key=hub_public_key,
            allowed_ips=allowed_ips,
            keepalive=keepalive,
        )

        tunnel.additional_properties = d
        return tunnel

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
