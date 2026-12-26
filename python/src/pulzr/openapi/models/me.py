from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.me_application_roles_type_0 import MeApplicationRolesType0
    from ..models.me_org import MeOrg
    from ..models.me_organization import MeOrganization


T = TypeVar("T", bound="Me")


@_attrs_define
class Me:
    """
    Attributes:
        sub (str): The person's id; for an API key, its owner's.
        email (None | str):
        name (None | str):
        is_net_admin (bool):
        is_staff (bool): Network staff, true even while viewing as a customer.
        is_org_admin (bool):
        memberships (list[str]): Org aliases.
        org (MeOrg | None):
        scopes (list[str] | None): An API key's effective scopes (`org:admin` drops out when the owner is no longer an
            org admin). Null for a signed-in person.
        viewing_as (None | str | Unset): The role staff are viewing as, or null.
        application_ids (list[UUID] | None | Unset): The applications this request may reach; null for every
            application. Set for a key limited to some, and for a member who is not an org admin unless their org lets
            members see every application. A request outside them is 403 -- see Authentication.
        application_roles (MeApplicationRolesType0 | None | Unset): A member's role in each application they hold one
            in, by application id. Null for an org admin, who needs none, and for a key.
        admin_granted (list[str] | Unset): Sub-orgs this person was just made admin of, from an invitation; the role is
            on their next token.
        organizations (list[MeOrganization] | Unset): Every org this person can open -- their memberships, then the sub-
            orgs those manage, which they work in by parent access. Empty for staff and keys.
        via_parent (None | str | Unset): The managing org the person is in the active org through, or null when they are
            a member of it.
    """

    sub: str
    email: None | str
    name: None | str
    is_net_admin: bool
    is_staff: bool
    is_org_admin: bool
    memberships: list[str]
    org: MeOrg | None
    scopes: list[str] | None
    viewing_as: None | str | Unset = UNSET
    application_ids: list[UUID] | None | Unset = UNSET
    application_roles: MeApplicationRolesType0 | None | Unset = UNSET
    admin_granted: list[str] | Unset = UNSET
    organizations: list[MeOrganization] | Unset = UNSET
    via_parent: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.me_application_roles_type_0 import MeApplicationRolesType0  # noqa: PLC0415
        from ..models.me_org import MeOrg  # noqa: PLC0415

        sub = self.sub

        email: None | str
        email = self.email

        name: None | str
        name = self.name

        is_net_admin = self.is_net_admin

        is_staff = self.is_staff

        is_org_admin = self.is_org_admin

        memberships = self.memberships

        org: dict[str, Any] | None
        if isinstance(self.org, MeOrg):
            org = self.org.to_dict()
        else:
            org = self.org

        scopes: list[str] | None
        if isinstance(self.scopes, list):
            scopes = self.scopes

        else:
            scopes = self.scopes

        viewing_as: None | str | Unset
        if isinstance(self.viewing_as, Unset):
            viewing_as = UNSET
        else:
            viewing_as = self.viewing_as

        application_ids: list[str] | None | Unset
        if isinstance(self.application_ids, Unset):
            application_ids = UNSET
        elif isinstance(self.application_ids, list):
            application_ids = []
            for application_ids_type_0_item_data in self.application_ids:
                application_ids_type_0_item = str(application_ids_type_0_item_data)
                application_ids.append(application_ids_type_0_item)

        else:
            application_ids = self.application_ids

        application_roles: dict[str, Any] | None | Unset
        if isinstance(self.application_roles, Unset):
            application_roles = UNSET
        elif isinstance(self.application_roles, MeApplicationRolesType0):
            application_roles = self.application_roles.to_dict()
        else:
            application_roles = self.application_roles

        admin_granted: list[str] | Unset = UNSET
        if not isinstance(self.admin_granted, Unset):
            admin_granted = self.admin_granted

        organizations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.organizations, Unset):
            organizations = []
            for organizations_item_data in self.organizations:
                organizations_item = organizations_item_data.to_dict()
                organizations.append(organizations_item)

        via_parent: None | str | Unset
        if isinstance(self.via_parent, Unset):
            via_parent = UNSET
        else:
            via_parent = self.via_parent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sub": sub,
                "email": email,
                "name": name,
                "isNetAdmin": is_net_admin,
                "isStaff": is_staff,
                "isOrgAdmin": is_org_admin,
                "memberships": memberships,
                "org": org,
                "scopes": scopes,
            }
        )
        if viewing_as is not UNSET:
            field_dict["viewingAs"] = viewing_as
        if application_ids is not UNSET:
            field_dict["applicationIds"] = application_ids
        if application_roles is not UNSET:
            field_dict["applicationRoles"] = application_roles
        if admin_granted is not UNSET:
            field_dict["adminGranted"] = admin_granted
        if organizations is not UNSET:
            field_dict["organizations"] = organizations
        if via_parent is not UNSET:
            field_dict["viaParent"] = via_parent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.me_application_roles_type_0 import MeApplicationRolesType0  # noqa: PLC0415
        from ..models.me_org import MeOrg  # noqa: PLC0415
        from ..models.me_organization import MeOrganization  # noqa: PLC0415

        d = dict(src_dict)
        sub = d.pop("sub")

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        is_net_admin = d.pop("isNetAdmin")

        is_staff = d.pop("isStaff")

        is_org_admin = d.pop("isOrgAdmin")

        memberships = cast(list[str], d.pop("memberships"))

        def _parse_org(data: object) -> MeOrg | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                org_type_0 = MeOrg.from_dict(data)

                return org_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MeOrg | None, data)

        org = _parse_org(d.pop("org"))

        def _parse_scopes(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scopes_type_0 = cast(list[str], data)

                return scopes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        scopes = _parse_scopes(d.pop("scopes"))

        def _parse_viewing_as(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        viewing_as = _parse_viewing_as(d.pop("viewingAs", UNSET))

        def _parse_application_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                application_ids_type_0 = []
                _application_ids_type_0 = data
                for application_ids_type_0_item_data in _application_ids_type_0:
                    application_ids_type_0_item = UUID(application_ids_type_0_item_data)

                    application_ids_type_0.append(application_ids_type_0_item)

                return application_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        application_ids = _parse_application_ids(d.pop("applicationIds", UNSET))

        def _parse_application_roles(
            data: object,
        ) -> MeApplicationRolesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                application_roles_type_0 = MeApplicationRolesType0.from_dict(data)

                return application_roles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MeApplicationRolesType0 | None | Unset, data)

        application_roles = _parse_application_roles(d.pop("applicationRoles", UNSET))

        admin_granted = cast(list[str], d.pop("adminGranted", UNSET))

        _organizations = d.pop("organizations", UNSET)
        organizations: list[MeOrganization] | Unset = UNSET
        if _organizations is not UNSET:
            organizations = []
            for organizations_item_data in _organizations:
                organizations_item = MeOrganization.from_dict(organizations_item_data)

                organizations.append(organizations_item)

        def _parse_via_parent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        via_parent = _parse_via_parent(d.pop("viaParent", UNSET))

        me = cls(
            sub=sub,
            email=email,
            name=name,
            is_net_admin=is_net_admin,
            is_staff=is_staff,
            is_org_admin=is_org_admin,
            memberships=memberships,
            org=org,
            scopes=scopes,
            viewing_as=viewing_as,
            application_ids=application_ids,
            application_roles=application_roles,
            admin_granted=admin_granted,
            organizations=organizations,
            via_parent=via_parent,
        )

        me.additional_properties = d
        return me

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
