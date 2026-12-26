from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_topology_response_node_lan_services_type_0_item import (
    GetTopologyResponseNodeLanServicesType0Item,
    check_get_topology_response_node_lan_services_type_0_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetTopologyResponseNodeLan")


@_attrs_define
class GetTopologyResponseNodeLan:
    """A client on a PulzrOS gateway's LAN, enrolled (`ip:` key) or not (`lan:<gateway>:<mac>`): where it is, and the
    management ports the gateway's port scan found it answering on, null before a scan reached it.

        Attributes:
            gateway_id (None | str | Unset):
            mac (None | str | Unset):
            address (None | str | Unset):
            port (None | str | Unset): The LAN port it is behind, such as lan1.
            services (list[GetTopologyResponseNodeLanServicesType0Item] | None | Unset):
    """

    gateway_id: None | str | Unset = UNSET
    mac: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    port: None | str | Unset = UNSET
    services: list[GetTopologyResponseNodeLanServicesType0Item] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id: None | str | Unset
        if isinstance(self.gateway_id, Unset):
            gateway_id = UNSET
        else:
            gateway_id = self.gateway_id

        mac: None | str | Unset
        if isinstance(self.mac, Unset):
            mac = UNSET
        else:
            mac = self.mac

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        port: None | str | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        services: list[int] | None | Unset
        if isinstance(self.services, Unset):
            services = UNSET
        elif isinstance(self.services, list):
            services = []
            for services_type_0_item_data in self.services:
                services_type_0_item: int = services_type_0_item_data
                services.append(services_type_0_item)

        else:
            services = self.services

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if mac is not UNSET:
            field_dict["mac"] = mac
        if address is not UNSET:
            field_dict["address"] = address
        if port is not UNSET:
            field_dict["port"] = port
        if services is not UNSET:
            field_dict["services"] = services

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_gateway_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId", UNSET))

        def _parse_mac(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mac = _parse_mac(d.pop("mac", UNSET))

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        def _parse_port(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        def _parse_services(
            data: object,
        ) -> list[GetTopologyResponseNodeLanServicesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                services_type_0 = []
                _services_type_0 = data
                for services_type_0_item_data in _services_type_0:
                    services_type_0_item = (
                        check_get_topology_response_node_lan_services_type_0_item(
                            services_type_0_item_data
                        )
                    )

                    services_type_0.append(services_type_0_item)

                return services_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetTopologyResponseNodeLanServicesType0Item] | None | Unset, data
            )

        services = _parse_services(d.pop("services", UNSET))

        get_topology_response_node_lan = cls(
            gateway_id=gateway_id,
            mac=mac,
            address=address,
            port=port,
            services=services,
        )

        get_topology_response_node_lan.additional_properties = d
        return get_topology_response_node_lan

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
