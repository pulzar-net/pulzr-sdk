from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.partner_sign_in_admin import PartnerSignInAdmin
    from ..models.partner_sign_in_check import PartnerSignInCheck
    from ..models.partner_sign_in_org_map_item import PartnerSignInOrgMapItem


T = TypeVar("T", bound="PartnerSignIn")


@_attrs_define
class PartnerSignIn:
    """A partner's sign-in (net-db 152 and 153). The IdP proves who someone is; their grants decide what they reach.

    Attributes:
        id (UUID | Unset):
        org (str | Unset): The partner organization's alias.
        org_name (str | Unset):
        issuer (str | Unset):
        jwks_url (str | Unset):
        client_id (str | Unset):
        audience (None | str | Unset):
        algorithms (list[str] | Unset):
        org_claim (str | Unset):
        subject_prefix (str | Unset):
        enabled (bool | Unset):
        admin (None | PartnerSignInAdmin | Unset):
        org_map (list[PartnerSignInOrgMapItem] | Unset):
        check (PartnerSignInCheck | Unset):
    """

    id: UUID | Unset = UNSET
    org: str | Unset = UNSET
    org_name: str | Unset = UNSET
    issuer: str | Unset = UNSET
    jwks_url: str | Unset = UNSET
    client_id: str | Unset = UNSET
    audience: None | str | Unset = UNSET
    algorithms: list[str] | Unset = UNSET
    org_claim: str | Unset = UNSET
    subject_prefix: str | Unset = UNSET
    enabled: bool | Unset = UNSET
    admin: None | PartnerSignInAdmin | Unset = UNSET
    org_map: list[PartnerSignInOrgMapItem] | Unset = UNSET
    check: PartnerSignInCheck | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.partner_sign_in_admin import PartnerSignInAdmin  # noqa: PLC0415

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        org = self.org

        org_name = self.org_name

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
            algorithms = self.algorithms

        org_claim = self.org_claim

        subject_prefix = self.subject_prefix

        enabled = self.enabled

        admin: dict[str, Any] | None | Unset
        if isinstance(self.admin, Unset):
            admin = UNSET
        elif isinstance(self.admin, PartnerSignInAdmin):
            admin = self.admin.to_dict()
        else:
            admin = self.admin

        org_map: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.org_map, Unset):
            org_map = []
            for org_map_item_data in self.org_map:
                org_map_item = org_map_item_data.to_dict()
                org_map.append(org_map_item)

        check: dict[str, Any] | Unset = UNSET
        if not isinstance(self.check, Unset):
            check = self.check.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if org is not UNSET:
            field_dict["org"] = org
        if org_name is not UNSET:
            field_dict["orgName"] = org_name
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
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if admin is not UNSET:
            field_dict["admin"] = admin
        if org_map is not UNSET:
            field_dict["orgMap"] = org_map
        if check is not UNSET:
            field_dict["check"] = check

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_sign_in_admin import PartnerSignInAdmin  # noqa: PLC0415
        from ..models.partner_sign_in_check import PartnerSignInCheck  # noqa: PLC0415
        from ..models.partner_sign_in_org_map_item import PartnerSignInOrgMapItem  # noqa: PLC0415

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        org = d.pop("org", UNSET)

        org_name = d.pop("orgName", UNSET)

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

        algorithms = cast(list[str], d.pop("algorithms", UNSET))

        org_claim = d.pop("orgClaim", UNSET)

        subject_prefix = d.pop("subjectPrefix", UNSET)

        enabled = d.pop("enabled", UNSET)

        def _parse_admin(data: object) -> None | PartnerSignInAdmin | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                admin_type_0 = PartnerSignInAdmin.from_dict(data)

                return admin_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PartnerSignInAdmin | Unset, data)

        admin = _parse_admin(d.pop("admin", UNSET))

        _org_map = d.pop("orgMap", UNSET)
        org_map: list[PartnerSignInOrgMapItem] | Unset = UNSET
        if _org_map is not UNSET:
            org_map = []
            for org_map_item_data in _org_map:
                org_map_item = PartnerSignInOrgMapItem.from_dict(org_map_item_data)

                org_map.append(org_map_item)

        _check = d.pop("check", UNSET)
        check: PartnerSignInCheck | Unset
        if isinstance(_check, Unset):
            check = UNSET
        else:
            check = PartnerSignInCheck.from_dict(_check)

        partner_sign_in = cls(
            id=id,
            org=org,
            org_name=org_name,
            issuer=issuer,
            jwks_url=jwks_url,
            client_id=client_id,
            audience=audience,
            algorithms=algorithms,
            org_claim=org_claim,
            subject_prefix=subject_prefix,
            enabled=enabled,
            admin=admin,
            org_map=org_map,
            check=check,
        )

        partner_sign_in.additional_properties = d
        return partner_sign_in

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
