from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_wifi_network_request_security import (
    UpdateWifiNetworkRequestSecurity,
    check_update_wifi_network_request_security,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_wifi_network_request_eap import UpdateWifiNetworkRequestEap


T = TypeVar("T", bound="UpdateWifiNetworkRequest")


@_attrs_define
class UpdateWifiNetworkRequest:
    """
    Attributes:
        ssid (str | Unset):
        security (UpdateWifiNetworkRequestSecurity | Unset): psk2 when left out.
        hidden (bool | Unset):
        key (None | str | Unset): The WPA key, 8 to 63 characters. Written only; on a change, a string replaces it and
            null clears it.
        eap (UpdateWifiNetworkRequestEap | Unset): 802.1X. The RADIUS server's certificate is pinned by its SHA-256, so
            the password never goes to an access point merely using the name.
    """

    ssid: str | Unset = UNSET
    security: UpdateWifiNetworkRequestSecurity | Unset = UNSET
    hidden: bool | Unset = UNSET
    key: None | str | Unset = UNSET
    eap: UpdateWifiNetworkRequestEap | Unset = UNSET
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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ssid is not UNSET:
            field_dict["ssid"] = ssid
        if security is not UNSET:
            field_dict["security"] = security
        if hidden is not UNSET:
            field_dict["hidden"] = hidden
        if key is not UNSET:
            field_dict["key"] = key
        if eap is not UNSET:
            field_dict["eap"] = eap

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_wifi_network_request_eap import UpdateWifiNetworkRequestEap  # noqa: PLC0415

        d = dict(src_dict)
        ssid = d.pop("ssid", UNSET)

        _security = d.pop("security", UNSET)
        security: UpdateWifiNetworkRequestSecurity | Unset
        if isinstance(_security, Unset):
            security = UNSET
        else:
            security = check_update_wifi_network_request_security(_security)

        hidden = d.pop("hidden", UNSET)

        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))

        _eap = d.pop("eap", UNSET)
        eap: UpdateWifiNetworkRequestEap | Unset
        if isinstance(_eap, Unset):
            eap = UNSET
        else:
            eap = UpdateWifiNetworkRequestEap.from_dict(_eap)

        update_wifi_network_request = cls(
            ssid=ssid,
            security=security,
            hidden=hidden,
            key=key,
            eap=eap,
        )

        update_wifi_network_request.additional_properties = d
        return update_wifi_network_request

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
