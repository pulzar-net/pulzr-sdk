from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.add_wifi_network_request_security import (
    AddWifiNetworkRequestSecurity,
    check_add_wifi_network_request_security,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.add_wifi_network_request_eap import AddWifiNetworkRequestEap


T = TypeVar("T", bound="AddWifiNetworkRequest")


@_attrs_define
class AddWifiNetworkRequest:
    """
    Attributes:
        ssid (str):
        security (AddWifiNetworkRequestSecurity | Unset): psk2 when left out.
        hidden (bool | Unset):
        key (None | str | Unset): The WPA key, 8 to 63 characters. Written only; on a change, a string replaces it and
            null clears it.
        eap (AddWifiNetworkRequestEap | Unset): 802.1X. The RADIUS server's certificate is pinned by its SHA-256, so the
            password never goes to an access point merely using the name.
        every_gateway (bool | Unset): Every gateway of the organization, now and to come.
        gateways (list[str] | Unset): Gateway EUIs that may use it.
    """

    ssid: str
    security: AddWifiNetworkRequestSecurity | Unset = UNSET
    hidden: bool | Unset = UNSET
    key: None | str | Unset = UNSET
    eap: AddWifiNetworkRequestEap | Unset = UNSET
    every_gateway: bool | Unset = UNSET
    gateways: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ssid = self.ssid

        security: str | Unset = UNSET
        if not isinstance(self.security, Unset):
            security = self.security

        hidden = self.hidden

        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        eap: dict[str, Any] | Unset = UNSET
        if not isinstance(self.eap, Unset):
            eap = self.eap.to_dict()

        every_gateway = self.every_gateway

        gateways: list[str] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = self.gateways

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ssid": ssid,
            }
        )
        if security is not UNSET:
            field_dict["security"] = security
        if hidden is not UNSET:
            field_dict["hidden"] = hidden
        if key is not UNSET:
            field_dict["key"] = key
        if eap is not UNSET:
            field_dict["eap"] = eap
        if every_gateway is not UNSET:
            field_dict["everyGateway"] = every_gateway
        if gateways is not UNSET:
            field_dict["gateways"] = gateways

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_wifi_network_request_eap import AddWifiNetworkRequestEap  # noqa: PLC0415

        d = dict(src_dict)
        ssid = d.pop("ssid")

        _security = d.pop("security", UNSET)
        security: AddWifiNetworkRequestSecurity | Unset
        if isinstance(_security, Unset):
            security = UNSET
        else:
            security = check_add_wifi_network_request_security(_security)

        hidden = d.pop("hidden", UNSET)

        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))

        _eap = d.pop("eap", UNSET)
        eap: AddWifiNetworkRequestEap | Unset
        if isinstance(_eap, Unset):
            eap = UNSET
        else:
            eap = AddWifiNetworkRequestEap.from_dict(_eap)

        every_gateway = d.pop("everyGateway", UNSET)

        gateways = cast(list[str], d.pop("gateways", UNSET))

        add_wifi_network_request = cls(
            ssid=ssid,
            security=security,
            hidden=hidden,
            key=key,
            eap=eap,
            every_gateway=every_gateway,
            gateways=gateways,
        )

        add_wifi_network_request.additional_properties = d
        return add_wifi_network_request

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
