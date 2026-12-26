from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.org_access_members_item import OrgAccessMembersItem
    from ..models.org_access_org import OrgAccessOrg
    from ..models.org_access_partner_admins_item import OrgAccessPartnerAdminsItem
    from ..models.org_access_partner_grants_item import OrgAccessPartnerGrantsItem
    from ..models.org_access_partner_type_0 import OrgAccessPartnerType0
    from ..models.org_access_via_parent_item import OrgAccessViaParentItem


T = TypeVar("T", bound="OrgAccess")


@_attrs_define
class OrgAccess:
    """
    Attributes:
        org (OrgAccessOrg | Unset):
        members (list[OrgAccessMembersItem] | Unset): Its own `net` members.
        via_parent (list[OrgAccessViaParentItem] | Unset): The people of each organization that manages it, by parent
            access.
        partner_admins (list[OrgAccessPartnerAdminsItem] | Unset): Partners whose admins reach it, signing in through
            their admin client.
        partner (None | OrgAccessPartnerType0 | Unset): The partner above it, its sign-ins, and the partner
            organizations the org map needs.
        partner_grants (list[OrgAccessPartnerGrantsItem] | Unset): The partner's people and their grants on it.
        can_grant (bool | Unset):
        unavailable (list[str] | Unset):
    """

    org: OrgAccessOrg | Unset = UNSET
    members: list[OrgAccessMembersItem] | Unset = UNSET
    via_parent: list[OrgAccessViaParentItem] | Unset = UNSET
    partner_admins: list[OrgAccessPartnerAdminsItem] | Unset = UNSET
    partner: None | OrgAccessPartnerType0 | Unset = UNSET
    partner_grants: list[OrgAccessPartnerGrantsItem] | Unset = UNSET
    can_grant: bool | Unset = UNSET
    unavailable: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.org_access_partner_type_0 import OrgAccessPartnerType0  # noqa: PLC0415

        org: dict[str, Any] | Unset = UNSET
        if not isinstance(self.org, Unset):
            org = self.org.to_dict()

        members: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.members, Unset):
            members = []
            for members_item_data in self.members:
                members_item = members_item_data.to_dict()
                members.append(members_item)

        via_parent: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.via_parent, Unset):
            via_parent = []
            for via_parent_item_data in self.via_parent:
                via_parent_item = via_parent_item_data.to_dict()
                via_parent.append(via_parent_item)

        partner_admins: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.partner_admins, Unset):
            partner_admins = []
            for partner_admins_item_data in self.partner_admins:
                partner_admins_item = partner_admins_item_data.to_dict()
                partner_admins.append(partner_admins_item)

        partner: dict[str, Any] | None | Unset
        if isinstance(self.partner, Unset):
            partner = UNSET
        elif isinstance(self.partner, OrgAccessPartnerType0):
            partner = self.partner.to_dict()
        else:
            partner = self.partner

        partner_grants: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.partner_grants, Unset):
            partner_grants = []
            for partner_grants_item_data in self.partner_grants:
                partner_grants_item = partner_grants_item_data.to_dict()
                partner_grants.append(partner_grants_item)

        can_grant = self.can_grant

        unavailable: list[str] | Unset = UNSET
        if not isinstance(self.unavailable, Unset):
            unavailable = self.unavailable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if org is not UNSET:
            field_dict["org"] = org
        if members is not UNSET:
            field_dict["members"] = members
        if via_parent is not UNSET:
            field_dict["viaParent"] = via_parent
        if partner_admins is not UNSET:
            field_dict["partnerAdmins"] = partner_admins
        if partner is not UNSET:
            field_dict["partner"] = partner
        if partner_grants is not UNSET:
            field_dict["partnerGrants"] = partner_grants
        if can_grant is not UNSET:
            field_dict["canGrant"] = can_grant
        if unavailable is not UNSET:
            field_dict["unavailable"] = unavailable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.org_access_members_item import OrgAccessMembersItem  # noqa: PLC0415
        from ..models.org_access_org import OrgAccessOrg  # noqa: PLC0415
        from ..models.org_access_partner_admins_item import OrgAccessPartnerAdminsItem  # noqa: PLC0415
        from ..models.org_access_partner_grants_item import OrgAccessPartnerGrantsItem  # noqa: PLC0415
        from ..models.org_access_partner_type_0 import OrgAccessPartnerType0  # noqa: PLC0415
        from ..models.org_access_via_parent_item import OrgAccessViaParentItem  # noqa: PLC0415

        d = dict(src_dict)
        _org = d.pop("org", UNSET)
        org: OrgAccessOrg | Unset
        if isinstance(_org, Unset):
            org = UNSET
        else:
            org = OrgAccessOrg.from_dict(_org)

        _members = d.pop("members", UNSET)
        members: list[OrgAccessMembersItem] | Unset = UNSET
        if _members is not UNSET:
            members = []
            for members_item_data in _members:
                members_item = OrgAccessMembersItem.from_dict(members_item_data)

                members.append(members_item)

        _via_parent = d.pop("viaParent", UNSET)
        via_parent: list[OrgAccessViaParentItem] | Unset = UNSET
        if _via_parent is not UNSET:
            via_parent = []
            for via_parent_item_data in _via_parent:
                via_parent_item = OrgAccessViaParentItem.from_dict(via_parent_item_data)

                via_parent.append(via_parent_item)

        _partner_admins = d.pop("partnerAdmins", UNSET)
        partner_admins: list[OrgAccessPartnerAdminsItem] | Unset = UNSET
        if _partner_admins is not UNSET:
            partner_admins = []
            for partner_admins_item_data in _partner_admins:
                partner_admins_item = OrgAccessPartnerAdminsItem.from_dict(
                    partner_admins_item_data
                )

                partner_admins.append(partner_admins_item)

        def _parse_partner(data: object) -> None | OrgAccessPartnerType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                partner_type_0 = OrgAccessPartnerType0.from_dict(data)

                return partner_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrgAccessPartnerType0 | Unset, data)

        partner = _parse_partner(d.pop("partner", UNSET))

        _partner_grants = d.pop("partnerGrants", UNSET)
        partner_grants: list[OrgAccessPartnerGrantsItem] | Unset = UNSET
        if _partner_grants is not UNSET:
            partner_grants = []
            for partner_grants_item_data in _partner_grants:
                partner_grants_item = OrgAccessPartnerGrantsItem.from_dict(
                    partner_grants_item_data
                )

                partner_grants.append(partner_grants_item)

        can_grant = d.pop("canGrant", UNSET)

        unavailable = cast(list[str], d.pop("unavailable", UNSET))

        org_access = cls(
            org=org,
            members=members,
            via_parent=via_parent,
            partner_admins=partner_admins,
            partner=partner,
            partner_grants=partner_grants,
            can_grant=can_grant,
            unavailable=unavailable,
        )

        org_access.additional_properties = d
        return org_access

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
