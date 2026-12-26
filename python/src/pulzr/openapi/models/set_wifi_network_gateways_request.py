from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetWifiNetworkGatewaysRequest")


@_attrs_define
class SetWifiNetworkGatewaysRequest:
    """
    Attributes:
        every_gateway (bool | Unset):
        gateways (list[str] | Unset):
    """

    every_gateway: bool | Unset = UNSET
    gateways: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        every_gateway = self.every_gateway

        gateways: list[str] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = self.gateways

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if every_gateway is not UNSET:
            field_dict["everyGateway"] = every_gateway
        if gateways is not UNSET:
            field_dict["gateways"] = gateways

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        every_gateway = d.pop("everyGateway", UNSET)

        gateways = cast(list[str], d.pop("gateways", UNSET))

        set_wifi_network_gateways_request = cls(
            every_gateway=every_gateway,
            gateways=gateways,
        )

        set_wifi_network_gateways_request.additional_properties = d
        return set_wifi_network_gateways_request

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
