from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerSignInInputAdmin")


@_attrs_define
class PartnerSignInInputAdmin:
    """
    Attributes:
        issuer (str | Unset):
        jwks_url (str | Unset):
        client_id (str | Unset):
    """

    issuer: str | Unset = UNSET
    jwks_url: str | Unset = UNSET
    client_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        issuer = self.issuer

        jwks_url = self.jwks_url

        client_id = self.client_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if jwks_url is not UNSET:
            field_dict["jwksUrl"] = jwks_url
        if client_id is not UNSET:
            field_dict["clientId"] = client_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        issuer = d.pop("issuer", UNSET)

        jwks_url = d.pop("jwksUrl", UNSET)

        client_id = d.pop("clientId", UNSET)

        partner_sign_in_input_admin = cls(
            issuer=issuer,
            jwks_url=jwks_url,
            client_id=client_id,
        )

        partner_sign_in_input_admin.additional_properties = d
        return partner_sign_in_input_admin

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
