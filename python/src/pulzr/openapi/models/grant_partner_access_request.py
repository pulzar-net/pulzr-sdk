from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.grant_partner_access_request_role import (
    GrantPartnerAccessRequestRole,
    check_grant_partner_access_request_role,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GrantPartnerAccessRequest")


@_attrs_define
class GrantPartnerAccessRequest:
    """
    Attributes:
        role (GrantPartnerAccessRequestRole):
        email (str | Unset):
        subject (str | Unset):
        sign_in (str | Unset): Which of the partner's sign-ins, when it has more than one.
    """

    role: GrantPartnerAccessRequestRole
    email: str | Unset = UNSET
    subject: str | Unset = UNSET
    sign_in: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role: str = self.role

        email = self.email

        subject = self.subject

        sign_in = self.sign_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "role": role,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if subject is not UNSET:
            field_dict["subject"] = subject
        if sign_in is not UNSET:
            field_dict["signIn"] = sign_in

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role = check_grant_partner_access_request_role(d.pop("role"))

        email = d.pop("email", UNSET)

        subject = d.pop("subject", UNSET)

        sign_in = d.pop("signIn", UNSET)

        grant_partner_access_request = cls(
            role=role,
            email=email,
            subject=subject,
            sign_in=sign_in,
        )

        grant_partner_access_request.additional_properties = d
        return grant_partner_access_request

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
