from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_wifi_networks_response_gateways_item import (
        ListWifiNetworksResponseGatewaysItem,
    )
    from ..models.list_wifi_networks_response_network import (
        ListWifiNetworksResponseNetwork,
    )


T = TypeVar("T", bound="ListWifiNetworksResponse")


@_attrs_define
class ListWifiNetworksResponse:
    """
    Attributes:
        networks (list[ListWifiNetworksResponseNetwork] | Unset):
        gateways (list[ListWifiNetworksResponseGatewaysItem] | Unset):
    """

    networks: list[ListWifiNetworksResponseNetwork] | Unset = UNSET
    gateways: list[ListWifiNetworksResponseGatewaysItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        networks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.networks, Unset):
            networks = []
            for networks_item_data in self.networks:
                networks_item = networks_item_data.to_dict()
                networks.append(networks_item)

        gateways: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = []
            for gateways_item_data in self.gateways:
                gateways_item = gateways_item_data.to_dict()
                gateways.append(gateways_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if networks is not UNSET:
            field_dict["networks"] = networks
        if gateways is not UNSET:
            field_dict["gateways"] = gateways

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_wifi_networks_response_gateways_item import (
            ListWifiNetworksResponseGatewaysItem,  # noqa: PLC0415
        )
        from ..models.list_wifi_networks_response_network import (
            ListWifiNetworksResponseNetwork,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _networks = d.pop("networks", UNSET)
        networks: list[ListWifiNetworksResponseNetwork] | Unset = UNSET
        if _networks is not UNSET:
            networks = []
            for networks_item_data in _networks:
                networks_item = ListWifiNetworksResponseNetwork.from_dict(
                    networks_item_data
                )

                networks.append(networks_item)

        _gateways = d.pop("gateways", UNSET)
        gateways: list[ListWifiNetworksResponseGatewaysItem] | Unset = UNSET
        if _gateways is not UNSET:
            gateways = []
            for gateways_item_data in _gateways:
                gateways_item = ListWifiNetworksResponseGatewaysItem.from_dict(
                    gateways_item_data
                )

                gateways.append(gateways_item)

        list_wifi_networks_response = cls(
            networks=networks,
            gateways=gateways,
        )

        list_wifi_networks_response.additional_properties = d
        return list_wifi_networks_response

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
