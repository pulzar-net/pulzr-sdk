from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.give_application_role_response_role import (
    GiveApplicationRoleResponseRole,
    check_give_application_role_response_role,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GiveApplicationRoleResponse")


@_attrs_define
class GiveApplicationRoleResponse:
    """
    Attributes:
        member_id (str):
        role (GiveApplicationRoleResponseRole):
        email (None | str | Unset):
        name (None | str | Unset):
        granted_by (None | str | Unset):
        granted_at (datetime.datetime | Unset):
    """

    member_id: str
    role: GiveApplicationRoleResponseRole
    email: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    granted_by: None | str | Unset = UNSET
    granted_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        member_id = self.member_id

        role: str = self.role

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        granted_by: None | str | Unset
        if isinstance(self.granted_by, Unset):
            granted_by = UNSET
        else:
            granted_by = self.granted_by

        granted_at: str | Unset = UNSET
        if not isinstance(self.granted_at, Unset):
            granted_at = self.granted_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "memberId": member_id,
                "role": role,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if name is not UNSET:
            field_dict["name"] = name
        if granted_by is not UNSET:
            field_dict["grantedBy"] = granted_by
        if granted_at is not UNSET:
            field_dict["grantedAt"] = granted_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        member_id = d.pop("memberId")

        role = check_give_application_role_response_role(d.pop("role"))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_granted_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        granted_by = _parse_granted_by(d.pop("grantedBy", UNSET))

        _granted_at = d.pop("grantedAt", UNSET)
        granted_at: datetime.datetime | Unset
        if isinstance(_granted_at, Unset):
            granted_at = UNSET
        else:
            granted_at = datetime.datetime.fromisoformat(_granted_at)

        give_application_role_response = cls(
            member_id=member_id,
            role=role,
            email=email,
            name=name,
            granted_by=granted_by,
            granted_at=granted_at,
        )

        give_application_role_response.additional_properties = d
        return give_application_role_response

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
