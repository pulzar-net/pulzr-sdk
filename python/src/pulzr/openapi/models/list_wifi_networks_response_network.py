from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_wifi_networks_response_network_origin import (
    ListWifiNetworksResponseNetworkOrigin,
    check_list_wifi_networks_response_network_origin,
)
from ..models.list_wifi_networks_response_network_security import (
    ListWifiNetworksResponseNetworkSecurity,
    check_list_wifi_networks_response_network_security,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_wifi_networks_response_network_eap_type_0 import (
        ListWifiNetworksResponseNetworkEapType0,
    )
    from ..models.list_wifi_networks_response_network_gateways_item import (
        ListWifiNetworksResponseNetworkGatewaysItem,
    )


T = TypeVar("T", bound="ListWifiNetworksResponseNetwork")


@_attrs_define
class ListWifiNetworksResponseNetwork:
    """
    Attributes:
        id (UUID | Unset):
        ssid (str | Unset):
        security (ListWifiNetworksResponseNetworkSecurity | Unset):
        hidden (bool | Unset):
        has_key (bool | Unset): Whether a key or 802.1X password is kept. Never the key itself.
        eap (ListWifiNetworksResponseNetworkEapType0 | None | Unset): Method, phase 2, username, outer identity and the
            pinned certificate; never the password.
        origin (ListWifiNetworksResponseNetworkOrigin | Unset):
        every_gateway (bool | Unset):
        gateways (list[ListWifiNetworksResponseNetworkGatewaysItem] | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    id: UUID | Unset = UNSET
    ssid: str | Unset = UNSET
    security: ListWifiNetworksResponseNetworkSecurity | Unset = UNSET
    hidden: bool | Unset = UNSET
    has_key: bool | Unset = UNSET
    eap: ListWifiNetworksResponseNetworkEapType0 | None | Unset = UNSET
    origin: ListWifiNetworksResponseNetworkOrigin | Unset = UNSET
    every_gateway: bool | Unset = UNSET
    gateways: list[ListWifiNetworksResponseNetworkGatewaysItem] | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_wifi_networks_response_network_eap_type_0 import (
            ListWifiNetworksResponseNetworkEapType0,  # noqa: PLC0415
        )

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        ssid = self.ssid

        security: str | Unset = UNSET
        if not isinstance(self.security, Unset):
            security = self.security

        hidden = self.hidden

        has_key = self.has_key

        eap: dict[str, Any] | None | Unset
        if isinstance(self.eap, Unset):
            eap = UNSET
        elif isinstance(self.eap, ListWifiNetworksResponseNetworkEapType0):
            eap = self.eap.to_dict()
        else:
            eap = self.eap

        origin: str | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin

        every_gateway = self.every_gateway

        gateways: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = []
            for gateways_item_data in self.gateways:
                gateways_item = gateways_item_data.to_dict()
                gateways.append(gateways_item)

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if ssid is not UNSET:
            field_dict["ssid"] = ssid
        if security is not UNSET:
            field_dict["security"] = security
        if hidden is not UNSET:
            field_dict["hidden"] = hidden
        if has_key is not UNSET:
            field_dict["hasKey"] = has_key
        if eap is not UNSET:
            field_dict["eap"] = eap
        if origin is not UNSET:
            field_dict["origin"] = origin
        if every_gateway is not UNSET:
            field_dict["everyGateway"] = every_gateway
        if gateways is not UNSET:
            field_dict["gateways"] = gateways
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_wifi_networks_response_network_eap_type_0 import (
            ListWifiNetworksResponseNetworkEapType0,  # noqa: PLC0415
        )
        from ..models.list_wifi_networks_response_network_gateways_item import (
            ListWifiNetworksResponseNetworkGatewaysItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        ssid = d.pop("ssid", UNSET)

        _security = d.pop("security", UNSET)
        security: ListWifiNetworksResponseNetworkSecurity | Unset
        if isinstance(_security, Unset):
            security = UNSET
        else:
            security = check_list_wifi_networks_response_network_security(_security)

        hidden = d.pop("hidden", UNSET)

        has_key = d.pop("hasKey", UNSET)

        def _parse_eap(
            data: object,
        ) -> ListWifiNetworksResponseNetworkEapType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                eap_type_0 = ListWifiNetworksResponseNetworkEapType0.from_dict(data)

                return eap_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListWifiNetworksResponseNetworkEapType0 | None | Unset, data)

        eap = _parse_eap(d.pop("eap", UNSET))

        _origin = d.pop("origin", UNSET)
        origin: ListWifiNetworksResponseNetworkOrigin | Unset
        if isinstance(_origin, Unset):
            origin = UNSET
        else:
            origin = check_list_wifi_networks_response_network_origin(_origin)

        every_gateway = d.pop("everyGateway", UNSET)

        _gateways = d.pop("gateways", UNSET)
        gateways: list[ListWifiNetworksResponseNetworkGatewaysItem] | Unset = UNSET
        if _gateways is not UNSET:
            gateways = []
            for gateways_item_data in _gateways:
                gateways_item = ListWifiNetworksResponseNetworkGatewaysItem.from_dict(
                    gateways_item_data
                )

                gateways.append(gateways_item)

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

        list_wifi_networks_response_network = cls(
            id=id,
            ssid=ssid,
            security=security,
            hidden=hidden,
            has_key=has_key,
            eap=eap,
            origin=origin,
            every_gateway=every_gateway,
            gateways=gateways,
            updated_at=updated_at,
        )

        list_wifi_networks_response_network.additional_properties = d
        return list_wifi_networks_response_network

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
