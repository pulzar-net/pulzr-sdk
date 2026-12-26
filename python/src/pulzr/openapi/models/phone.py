from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.phone_apns_env import PhoneApnsEnv, check_phone_apns_env
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.phone_capabilities import PhoneCapabilities


T = TypeVar("T", bound="Phone")


@_attrs_define
class Phone:
    """
    Attributes:
        id (UUID | Unset):
        name (str | Unset):
        apns_env (PhoneApnsEnv | Unset):
        signin (bool | Unset): Used to approve this person's sign-ins.
        has_key (bool | Unset): Whether it can sign an approval.
        capabilities (PhoneCapabilities | Unset): What the app said it can do when it last launched.
        created_at (datetime.datetime | Unset):
        last_seen_at (datetime.datetime | None | Unset):
    """

    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    apns_env: PhoneApnsEnv | Unset = UNSET
    signin: bool | Unset = UNSET
    has_key: bool | Unset = UNSET
    capabilities: PhoneCapabilities | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    last_seen_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        apns_env: str | Unset = UNSET
        if not isinstance(self.apns_env, Unset):
            apns_env = self.apns_env

        signin = self.signin

        has_key = self.has_key

        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        last_seen_at: None | str | Unset
        if isinstance(self.last_seen_at, Unset):
            last_seen_at = UNSET
        elif isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = self.last_seen_at.isoformat()
        else:
            last_seen_at = self.last_seen_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if apns_env is not UNSET:
            field_dict["apnsEnv"] = apns_env
        if signin is not UNSET:
            field_dict["signin"] = signin
        if has_key is not UNSET:
            field_dict["hasKey"] = has_key
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if last_seen_at is not UNSET:
            field_dict["lastSeenAt"] = last_seen_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.phone_capabilities import PhoneCapabilities  # noqa: PLC0415

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        _apns_env = d.pop("apnsEnv", UNSET)
        apns_env: PhoneApnsEnv | Unset
        if isinstance(_apns_env, Unset):
            apns_env = UNSET
        else:
            apns_env = check_phone_apns_env(_apns_env)

        signin = d.pop("signin", UNSET)

        has_key = d.pop("hasKey", UNSET)

        _capabilities = d.pop("capabilities", UNSET)
        capabilities: PhoneCapabilities | Unset
        if isinstance(_capabilities, Unset):
            capabilities = UNSET
        else:
            capabilities = PhoneCapabilities.from_dict(_capabilities)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        def _parse_last_seen_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_seen_at = _parse_last_seen_at(d.pop("lastSeenAt", UNSET))

        phone = cls(
            id=id,
            name=name,
            apns_env=apns_env,
            signin=signin,
            has_key=has_key,
            capabilities=capabilities,
            created_at=created_at,
            last_seen_at=last_seen_at,
        )

        phone.additional_properties = d
        return phone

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
