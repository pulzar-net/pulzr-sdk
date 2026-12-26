from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_invitations_response_result_item_role import (
    ListInvitationsResponseResultItemRole,
    check_list_invitations_response_result_item_role,
)
from ..models.list_invitations_response_result_item_status import (
    ListInvitationsResponseResultItemStatus,
    check_list_invitations_response_result_item_status,
)

T = TypeVar("T", bound="ListInvitationsResponseResultItem")


@_attrs_define
class ListInvitationsResponseResultItem:
    """
    Attributes:
        id (UUID):
        email (str):
        name (None | str):
        role (ListInvitationsResponseResultItemRole): What they become when they join.
        status (ListInvitationsResponseResultItemStatus):
        sent_at (int): Unix seconds.
        expires_at (int): Unix seconds.
    """

    id: UUID
    email: str
    name: None | str
    role: ListInvitationsResponseResultItemRole
    status: ListInvitationsResponseResultItemStatus
    sent_at: int
    expires_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        email = self.email

        name: None | str
        name = self.name

        role: str = self.role

        status: str = self.status

        sent_at = self.sent_at

        expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "email": email,
                "name": name,
                "role": role,
                "status": status,
                "sentAt": sent_at,
                "expiresAt": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        email = d.pop("email")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        role = check_list_invitations_response_result_item_role(d.pop("role"))

        status = check_list_invitations_response_result_item_status(d.pop("status"))

        sent_at = d.pop("sentAt")

        expires_at = d.pop("expiresAt")

        list_invitations_response_result_item = cls(
            id=id,
            email=email,
            name=name,
            role=role,
            status=status,
            sent_at=sent_at,
            expires_at=expires_at,
        )

        list_invitations_response_result_item.additional_properties = d
        return list_invitations_response_result_item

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
