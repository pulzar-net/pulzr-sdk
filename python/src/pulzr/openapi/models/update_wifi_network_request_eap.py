from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_wifi_network_request_eap_method import (
    UpdateWifiNetworkRequestEapMethod,
    check_update_wifi_network_request_eap_method,
)
from ..models.update_wifi_network_request_eap_phase_2 import (
    UpdateWifiNetworkRequestEapPhase2,
    check_update_wifi_network_request_eap_phase_2,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWifiNetworkRequestEap")


@_attrs_define
class UpdateWifiNetworkRequestEap:
    """802.1X. The RADIUS server's certificate is pinned by its SHA-256, so the password never goes to an access point
    merely using the name.

        Attributes:
            method (UpdateWifiNetworkRequestEapMethod | Unset):
            phase2 (UpdateWifiNetworkRequestEapPhase2 | Unset):
            identity (str | Unset):
            anonymous_identity (str | Unset):
            password (str | Unset): Written only.
            cert_hash (str | Unset):
            cert_subject (str | Unset):
    """

    method: UpdateWifiNetworkRequestEapMethod | Unset = UNSET
    phase2: UpdateWifiNetworkRequestEapPhase2 | Unset = UNSET
    identity: str | Unset = UNSET
    anonymous_identity: str | Unset = UNSET
    password: str | Unset = UNSET
    cert_hash: str | Unset = UNSET
    cert_subject: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method

        phase2: str | Unset = UNSET
        if not isinstance(self.phase2, Unset):
            phase2 = self.phase2

        identity = self.identity

        anonymous_identity = self.anonymous_identity

        password = self.password

        cert_hash = self.cert_hash

        cert_subject = self.cert_subject

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if method is not UNSET:
            field_dict["method"] = method
        if phase2 is not UNSET:
            field_dict["phase2"] = phase2
        if identity is not UNSET:
            field_dict["identity"] = identity
        if anonymous_identity is not UNSET:
            field_dict["anonymousIdentity"] = anonymous_identity
        if password is not UNSET:
            field_dict["password"] = password
        if cert_hash is not UNSET:
            field_dict["certHash"] = cert_hash
        if cert_subject is not UNSET:
            field_dict["certSubject"] = cert_subject

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _method = d.pop("method", UNSET)
        method: UpdateWifiNetworkRequestEapMethod | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = check_update_wifi_network_request_eap_method(_method)

        _phase2 = d.pop("phase2", UNSET)
        phase2: UpdateWifiNetworkRequestEapPhase2 | Unset
        if isinstance(_phase2, Unset):
            phase2 = UNSET
        else:
            phase2 = check_update_wifi_network_request_eap_phase_2(_phase2)

        identity = d.pop("identity", UNSET)

        anonymous_identity = d.pop("anonymousIdentity", UNSET)

        password = d.pop("password", UNSET)

        cert_hash = d.pop("certHash", UNSET)

        cert_subject = d.pop("certSubject", UNSET)

        update_wifi_network_request_eap = cls(
            method=method,
            phase2=phase2,
            identity=identity,
            anonymous_identity=anonymous_identity,
            password=password,
            cert_hash=cert_hash,
            cert_subject=cert_subject,
        )

        update_wifi_network_request_eap.additional_properties = d
        return update_wifi_network_request_eap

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
