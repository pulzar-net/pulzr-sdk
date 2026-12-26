from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.me_org_parent_access_type_0 import (
    MeOrgParentAccessType0,
    check_me_org_parent_access_type_0,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.me_org_parent import MeOrgParent
    from ..models.me_org_quotas import MeOrgQuotas
    from ..models.me_org_usage import MeOrgUsage


T = TypeVar("T", bound="MeOrg")


@_attrs_define
class MeOrg:
    """
    Attributes:
        id (UUID):
        alias (str):
        display_name (str):
        quotas (MeOrgQuotas): The org's quota row as stored, snake_case, `{}` when none. Null limits are unlimited.
        usage (MeOrgUsage): `{}` when the org has no quota row.
        members_see_all (bool | Unset): Whether members see every application as viewers, whatever their roles.
        operates_network (bool | Unset): Pulzr's own organization, which keeps Pulzr-operated Basic Station gateways and
            their firmware.
        parent (MeOrgParent | None | Unset): The organization this one is a sub-org of, or null.
        parent_access (MeOrgParentAccessType0 | None | Unset): Whether the parent's people work in this org (managed) or
            not (private); null at the top.
        sub_orgs (int | Unset): How many sub-orgs this organization has.
    """

    id: UUID
    alias: str
    display_name: str
    quotas: MeOrgQuotas
    usage: MeOrgUsage
    members_see_all: bool | Unset = UNSET
    operates_network: bool | Unset = UNSET
    parent: MeOrgParent | None | Unset = UNSET
    parent_access: MeOrgParentAccessType0 | None | Unset = UNSET
    sub_orgs: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.me_org_parent import MeOrgParent  # noqa: PLC0415

        id = str(self.id)

        alias = self.alias

        display_name = self.display_name

        quotas = self.quotas.to_dict()

        usage = self.usage.to_dict()

        members_see_all = self.members_see_all

        operates_network = self.operates_network

        parent: dict[str, Any] | None | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        elif isinstance(self.parent, MeOrgParent):
            parent = self.parent.to_dict()
        else:
            parent = self.parent

        parent_access: None | str | Unset
        if isinstance(self.parent_access, Unset):
            parent_access = UNSET
        elif isinstance(self.parent_access, str):
            parent_access = self.parent_access
        else:
            parent_access = self.parent_access

        sub_orgs = self.sub_orgs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "alias": alias,
                "displayName": display_name,
                "quotas": quotas,
                "usage": usage,
            }
        )
        if members_see_all is not UNSET:
            field_dict["membersSeeAll"] = members_see_all
        if operates_network is not UNSET:
            field_dict["operatesNetwork"] = operates_network
        if parent is not UNSET:
            field_dict["parent"] = parent
        if parent_access is not UNSET:
            field_dict["parentAccess"] = parent_access
        if sub_orgs is not UNSET:
            field_dict["subOrgs"] = sub_orgs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.me_org_parent import MeOrgParent  # noqa: PLC0415
        from ..models.me_org_quotas import MeOrgQuotas  # noqa: PLC0415
        from ..models.me_org_usage import MeOrgUsage  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        alias = d.pop("alias")

        display_name = d.pop("displayName")

        quotas = MeOrgQuotas.from_dict(d.pop("quotas"))

        usage = MeOrgUsage.from_dict(d.pop("usage"))

        members_see_all = d.pop("membersSeeAll", UNSET)

        operates_network = d.pop("operatesNetwork", UNSET)

        def _parse_parent(data: object) -> MeOrgParent | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                parent_type_0 = MeOrgParent.from_dict(data)

                return parent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MeOrgParent | None | Unset, data)

        parent = _parse_parent(d.pop("parent", UNSET))

        def _parse_parent_access(data: object) -> MeOrgParentAccessType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_access_type_0 = check_me_org_parent_access_type_0(data)

                return parent_access_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MeOrgParentAccessType0 | None | Unset, data)

        parent_access = _parse_parent_access(d.pop("parentAccess", UNSET))

        sub_orgs = d.pop("subOrgs", UNSET)

        me_org = cls(
            id=id,
            alias=alias,
            display_name=display_name,
            quotas=quotas,
            usage=usage,
            members_see_all=members_see_all,
            operates_network=operates_network,
            parent=parent,
            parent_access=parent_access,
            sub_orgs=sub_orgs,
        )

        me_org.additional_properties = d
        return me_org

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
