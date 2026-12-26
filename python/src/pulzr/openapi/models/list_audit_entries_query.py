from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListAuditEntriesQuery")


@_attrs_define
class ListAuditEntriesQuery:
    """
    Attributes:
        limit (int | Unset):  Default: 100.
        action (str | Unset): Prefix match. `downlink.` matches every downlink action, `cs.` every LNS-compatible call.
        user (str | Unset): Exact email of the person who acted.
        all_orgs (Literal['true'] | Unset): Network staff only; `true` reads every organization. Ignored for anyone
            else.
    """

    limit: int | Unset = 100
    action: str | Unset = UNSET
    user: str | Unset = UNSET
    all_orgs: Literal["true"] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        action = self.action

        user = self.user

        all_orgs = self.all_orgs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if limit is not UNSET:
            field_dict["limit"] = limit
        if action is not UNSET:
            field_dict["action"] = action
        if user is not UNSET:
            field_dict["user"] = user
        if all_orgs is not UNSET:
            field_dict["allOrgs"] = all_orgs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit", UNSET)

        action = d.pop("action", UNSET)

        user = d.pop("user", UNSET)

        all_orgs = cast(Literal["true"] | Unset, d.pop("allOrgs", UNSET))
        if all_orgs != "true" and not isinstance(all_orgs, Unset):
            raise ValueError(f"allOrgs must match const 'true', got '{all_orgs}'")

        list_audit_entries_query = cls(
            limit=limit,
            action=action,
            user=user,
            all_orgs=all_orgs,
        )

        list_audit_entries_query.additional_properties = d
        return list_audit_entries_query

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
