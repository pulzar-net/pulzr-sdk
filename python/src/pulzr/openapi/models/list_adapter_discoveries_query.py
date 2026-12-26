from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListAdapterDiscoveriesQuery")


@_attrs_define
class ListAdapterDiscoveriesQuery:
    """
    Attributes:
        gateway (str | Unset): Only this gateway's.
        ip_device (str | Unset): Only the units on this IP device's own buses (adapter `dev-<EUI>`).
    """

    gateway: str | Unset = UNSET
    ip_device: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway = self.gateway

        ip_device = self.ip_device

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if ip_device is not UNSET:
            field_dict["ipDevice"] = ip_device

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway = d.pop("gateway", UNSET)

        ip_device = d.pop("ipDevice", UNSET)

        list_adapter_discoveries_query = cls(
            gateway=gateway,
            ip_device=ip_device,
        )

        list_adapter_discoveries_query.additional_properties = d
        return list_adapter_discoveries_query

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
