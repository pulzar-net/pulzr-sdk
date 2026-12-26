from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roaming_policy_profile import RoamingPolicyProfile


T = TypeVar("T", bound="RoamingPolicy")


@_attrs_define
class RoamingPolicy:
    """
    Attributes:
        allow_roaming (bool):
        available (bool):
        profiles (list[RoamingPolicyProfile] | None):
        in_sync (bool | None):
        updated_by (None | str | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    allow_roaming: bool
    available: bool
    profiles: list[RoamingPolicyProfile] | None
    in_sync: bool | None
    updated_by: None | str | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow_roaming = self.allow_roaming

        available = self.available

        profiles: list[dict[str, Any]] | None
        if isinstance(self.profiles, list):
            profiles = []
            for profiles_type_0_item_data in self.profiles:
                profiles_type_0_item = profiles_type_0_item_data.to_dict()
                profiles.append(profiles_type_0_item)

        else:
            profiles = self.profiles

        in_sync: bool | None
        in_sync = self.in_sync

        updated_by: None | str | Unset
        if isinstance(self.updated_by, Unset):
            updated_by = UNSET
        else:
            updated_by = self.updated_by

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allowRoaming": allow_roaming,
                "available": available,
                "profiles": profiles,
                "inSync": in_sync,
            }
        )
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roaming_policy_profile import RoamingPolicyProfile  # noqa: PLC0415

        d = dict(src_dict)
        allow_roaming = d.pop("allowRoaming")

        available = d.pop("available")

        def _parse_profiles(data: object) -> list[RoamingPolicyProfile] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                profiles_type_0 = []
                _profiles_type_0 = data
                for profiles_type_0_item_data in _profiles_type_0:
                    profiles_type_0_item = RoamingPolicyProfile.from_dict(
                        profiles_type_0_item_data
                    )

                    profiles_type_0.append(profiles_type_0_item)

                return profiles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RoamingPolicyProfile] | None, data)

        profiles = _parse_profiles(d.pop("profiles"))

        def _parse_in_sync(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        in_sync = _parse_in_sync(d.pop("inSync"))

        def _parse_updated_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        updated_by = _parse_updated_by(d.pop("updatedBy", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

        roaming_policy = cls(
            allow_roaming=allow_roaming,
            available=available,
            profiles=profiles,
            in_sync=in_sync,
            updated_by=updated_by,
            updated_at=updated_at,
        )

        roaming_policy.additional_properties = d
        return roaming_policy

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
