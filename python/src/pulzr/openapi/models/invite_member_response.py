from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invite_member_response_role import (
    InviteMemberResponseRole,
    check_invite_member_response_role,
)

T = TypeVar("T", bound="InviteMemberResponse")


@_attrs_define
class InviteMemberResponse:
    """
    Attributes:
        email (str):
        role (InviteMemberResponseRole):
        invited (bool):
    """

    email: str
    role: InviteMemberResponseRole
    invited: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        role: str = self.role

        invited = self.invited

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "role": role,
                "invited": invited,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        role = check_invite_member_response_role(d.pop("role"))

        invited = d.pop("invited")

        invite_member_response = cls(
            email=email,
            role=role,
            invited=invited,
        )

        invite_member_response.additional_properties = d
        return invite_member_response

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
