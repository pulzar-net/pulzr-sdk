from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invite_member_request_role import (
    InviteMemberRequestRole,
    check_invite_member_request_role,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="InviteMemberRequest")


@_attrs_define
class InviteMemberRequest:
    """
    Attributes:
        email (str):
        role (InviteMemberRequestRole | Unset):  Default: 'member'.
        first_name (str | Unset): Greets them in the invitation email, with `lastName`.
        last_name (str | Unset):
    """

    email: str
    role: InviteMemberRequestRole | Unset = "member"
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role

        first_name = self.first_name

        last_name = self.last_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
            }
        )
        if role is not UNSET:
            field_dict["role"] = role
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        _role = d.pop("role", UNSET)
        role: InviteMemberRequestRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = check_invite_member_request_role(_role)

        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        invite_member_request = cls(
            email=email,
            role=role,
            first_name=first_name,
            last_name=last_name,
        )

        invite_member_request.additional_properties = d
        return invite_member_request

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
