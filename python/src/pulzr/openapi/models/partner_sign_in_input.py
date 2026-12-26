from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.partner_sign_in_input_algorithms_item import (
    PartnerSignInInputAlgorithmsItem,
    check_partner_sign_in_input_algorithms_item,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.partner_sign_in_input_admin import PartnerSignInInputAdmin


T = TypeVar("T", bound="PartnerSignInInput")


@_attrs_define
class PartnerSignInInput:
    """
    Attributes:
        org (str | Unset): The partner organization's alias; on create only.
        issuer (str | Unset):
        jwks_url (str | Unset):
        client_id (str | Unset):
        audience (None | str | Unset):
        algorithms (list[PartnerSignInInputAlgorithmsItem] | Unset):
        org_claim (str | Unset):
        subject_prefix (str | Unset):
        admin (None | PartnerSignInInputAdmin | Unset):
    """

    org: str | Unset = UNSET
    issuer: str | Unset = UNSET
    jwks_url: str | Unset = UNSET
    client_id: str | Unset = UNSET
    audience: None | str | Unset = UNSET
    algorithms: list[PartnerSignInInputAlgorithmsItem] | Unset = UNSET
    org_claim: str | Unset = UNSET
    subject_prefix: str | Unset = UNSET
    admin: None | PartnerSignInInputAdmin | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.partner_sign_in_input_admin import PartnerSignInInputAdmin  # noqa: PLC0415

        org = self.org

        issuer = self.issuer

        jwks_url = self.jwks_url

        client_id = self.client_id

        audience: None | str | Unset
        if isinstance(self.audience, Unset):
            audience = UNSET
        else:
            audience = self.audience

        algorithms: list[str] | Unset = UNSET
        if not isinstance(self.algorithms, Unset):
            algorithms = []
            for algorithms_item_data in self.algorithms:
                algorithms_item: str = algorithms_item_data
                algorithms.append(algorithms_item)

        org_claim = self.org_claim

        subject_prefix = self.subject_prefix

        admin: dict[str, Any] | None | Unset
        if isinstance(self.admin, Unset):
            admin = UNSET
        elif isinstance(self.admin, PartnerSignInInputAdmin):
            admin = self.admin.to_dict()
        else:
            admin = self.admin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if org is not UNSET:
            field_dict["org"] = org
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if jwks_url is not UNSET:
            field_dict["jwksUrl"] = jwks_url
        if client_id is not UNSET:
            field_dict["clientId"] = client_id
        if audience is not UNSET:
            field_dict["audience"] = audience
        if algorithms is not UNSET:
            field_dict["algorithms"] = algorithms
        if org_claim is not UNSET:
            field_dict["orgClaim"] = org_claim
        if subject_prefix is not UNSET:
            field_dict["subjectPrefix"] = subject_prefix
        if admin is not UNSET:
            field_dict["admin"] = admin

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_sign_in_input_admin import PartnerSignInInputAdmin  # noqa: PLC0415

        d = dict(src_dict)
        org = d.pop("org", UNSET)

        issuer = d.pop("issuer", UNSET)

        jwks_url = d.pop("jwksUrl", UNSET)

        client_id = d.pop("clientId", UNSET)

        def _parse_audience(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        audience = _parse_audience(d.pop("audience", UNSET))

        _algorithms = d.pop("algorithms", UNSET)
        algorithms: list[PartnerSignInInputAlgorithmsItem] | Unset = UNSET
        if _algorithms is not UNSET:
            algorithms = []
            for algorithms_item_data in _algorithms:
                algorithms_item = check_partner_sign_in_input_algorithms_item(
                    algorithms_item_data
                )

                algorithms.append(algorithms_item)

        org_claim = d.pop("orgClaim", UNSET)

        subject_prefix = d.pop("subjectPrefix", UNSET)

        def _parse_admin(data: object) -> None | PartnerSignInInputAdmin | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                admin_type_0 = PartnerSignInInputAdmin.from_dict(data)

                return admin_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PartnerSignInInputAdmin | Unset, data)

        admin = _parse_admin(d.pop("admin", UNSET))

        partner_sign_in_input = cls(
            org=org,
            issuer=issuer,
            jwks_url=jwks_url,
            client_id=client_id,
            audience=audience,
            algorithms=algorithms,
            org_claim=org_claim,
            subject_prefix=subject_prefix,
            admin=admin,
        )

        partner_sign_in_input.additional_properties = d
        return partner_sign_in_input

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
