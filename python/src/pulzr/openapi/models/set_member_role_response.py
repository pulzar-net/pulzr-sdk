from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.set_member_role_response_role import (
    SetMemberRoleResponseRole,
    check_set_member_role_response_role,
)

T = TypeVar("T", bound="SetMemberRoleResponse")


@_attrs_define
class SetMemberRoleResponse:
    """
    Attributes:
        id (str):
        email (None | str):
        name (None | str):
        role (SetMemberRoleResponseRole):
        enabled (bool):
        email_verified (bool):
        you (bool):
        changed (bool):
    """

    id: str
    email: None | str
    name: None | str
    role: SetMemberRoleResponseRole
    enabled: bool
    email_verified: bool
    you: bool
    changed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        email: None | str
        email = self.email

        name: None | str
        name = self.name

        role: str = self.role

        enabled = self.enabled

        email_verified = self.email_verified

        you = self.you

        changed = self.changed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "email": email,
                "name": name,
                "role": role,
                "enabled": enabled,
                "emailVerified": email_verified,
                "you": you,
                "changed": changed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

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

        role = check_set_member_role_response_role(d.pop("role"))

        enabled = d.pop("enabled")

        email_verified = d.pop("emailVerified")

        you = d.pop("you")

        changed = d.pop("changed")

        set_member_role_response = cls(
            id=id,
            email=email,
            name=name,
            role=role,
            enabled=enabled,
            email_verified=email_verified,
            you=you,
            changed=changed,
        )

        set_member_role_response.additional_properties = d
        return set_member_role_response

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
