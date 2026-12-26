from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VpnNetwork")


@_attrs_define
class VpnNetwork:
    """
    Attributes:
        name (str | Unset):
        endpoint (str | Unset): host:port a device dials.
        subnet (str | Unset): What a device's config routes. The hub decides what in it the device reaches.
        hub_address (str | Unset):
        shared (bool | Unset): Pulzr's shared hub rather than the org's own.
        ready (bool | Unset): False until the hub has reported its key; no device can be added before.
    """

    name: str | Unset = UNSET
    endpoint: str | Unset = UNSET
    subnet: str | Unset = UNSET
    hub_address: str | Unset = UNSET
    shared: bool | Unset = UNSET
    ready: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        endpoint = self.endpoint

        subnet = self.subnet

        hub_address = self.hub_address

        shared = self.shared

        ready = self.ready

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if subnet is not UNSET:
            field_dict["subnet"] = subnet
        if hub_address is not UNSET:
            field_dict["hubAddress"] = hub_address
        if shared is not UNSET:
            field_dict["shared"] = shared
        if ready is not UNSET:
            field_dict["ready"] = ready

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        endpoint = d.pop("endpoint", UNSET)

        subnet = d.pop("subnet", UNSET)

        hub_address = d.pop("hubAddress", UNSET)

        shared = d.pop("shared", UNSET)

        ready = d.pop("ready", UNSET)

        vpn_network = cls(
            name=name,
            endpoint=endpoint,
            subnet=subnet,
            hub_address=hub_address,
            shared=shared,
            ready=ready,
        )

        vpn_network.additional_properties = d
        return vpn_network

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
