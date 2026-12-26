from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OfferGatewayRequest")


@_attrs_define
class OfferGatewayRequest:
    """
    Attributes:
        to_org (str | Unset): The receiving organization's alias.
        org_id (UUID | Unset): Network staff only. Move it to this organization now.
        confirm (str | Unset):
        note (str | Unset):
    """

    to_org: str | Unset = UNSET
    org_id: UUID | Unset = UNSET
    confirm: str | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        to_org = self.to_org

        org_id: str | Unset = UNSET
        if not isinstance(self.org_id, Unset):
            org_id = str(self.org_id)

        confirm = self.confirm

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if to_org is not UNSET:
            field_dict["toOrg"] = to_org
        if org_id is not UNSET:
            field_dict["orgId"] = org_id
        if confirm is not UNSET:
            field_dict["confirm"] = confirm
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        to_org = d.pop("toOrg", UNSET)

        _org_id = d.pop("orgId", UNSET)
        org_id: UUID | Unset
        if isinstance(_org_id, Unset):
            org_id = UNSET
        else:
            org_id = UUID(_org_id)

        confirm = d.pop("confirm", UNSET)

        note = d.pop("note", UNSET)

        offer_gateway_request = cls(
            to_org=to_org,
            org_id=org_id,
            confirm=confirm,
            note=note,
        )

        offer_gateway_request.additional_properties = d
        return offer_gateway_request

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
