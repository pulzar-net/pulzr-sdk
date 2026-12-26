from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.audit_entry_detail_type_0 import AuditEntryDetailType0


T = TypeVar("T", bound="AuditEntry")


@_attrs_define
class AuditEntry:
    """
    Attributes:
        id (int):
        action (str):
        target (None | str):
        detail (AuditEntryDetailType0 | None):
        user_email (None | str):
        client_ip (None | str):
        org_alias (None | str):
        by_staff (bool): Pulzr staff made this change. `detail.staff` names who.
        created_at (datetime.datetime):
    """

    id: int
    action: str
    target: None | str
    detail: AuditEntryDetailType0 | None
    user_email: None | str
    client_ip: None | str
    org_alias: None | str
    by_staff: bool
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.audit_entry_detail_type_0 import AuditEntryDetailType0  # noqa: PLC0415

        id = self.id

        action = self.action

        target: None | str
        target = self.target

        detail: dict[str, Any] | None
        if isinstance(self.detail, AuditEntryDetailType0):
            detail = self.detail.to_dict()
        else:
            detail = self.detail

        user_email: None | str
        user_email = self.user_email

        client_ip: None | str
        client_ip = self.client_ip

        org_alias: None | str
        org_alias = self.org_alias

        by_staff = self.by_staff

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "action": action,
                "target": target,
                "detail": detail,
                "userEmail": user_email,
                "clientIp": client_ip,
                "orgAlias": org_alias,
                "byStaff": by_staff,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_entry_detail_type_0 import AuditEntryDetailType0  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        action = d.pop("action")

        def _parse_target(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target = _parse_target(d.pop("target"))

        def _parse_detail(data: object) -> AuditEntryDetailType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                detail_type_0 = AuditEntryDetailType0.from_dict(data)

                return detail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AuditEntryDetailType0 | None, data)

        detail = _parse_detail(d.pop("detail"))

        def _parse_user_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        user_email = _parse_user_email(d.pop("userEmail"))

        def _parse_client_ip(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        client_ip = _parse_client_ip(d.pop("clientIp"))

        def _parse_org_alias(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        org_alias = _parse_org_alias(d.pop("orgAlias"))

        by_staff = d.pop("byStaff")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        audit_entry = cls(
            id=id,
            action=action,
            target=target,
            detail=detail,
            user_email=user_email,
            client_ip=client_ip,
            org_alias=org_alias,
            by_staff=by_staff,
            created_at=created_at,
        )

        audit_entry.additional_properties = d
        return audit_entry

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
