from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_roaming_policy_query_profiles import (
    GetRoamingPolicyQueryProfiles,
    check_get_roaming_policy_query_profiles,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetRoamingPolicyQuery")


@_attrs_define
class GetRoamingPolicyQuery:
    """
    Attributes:
        profiles (GetRoamingPolicyQueryProfiles | Unset): Read each device profile's own setting from the LNS.
    """

    profiles: GetRoamingPolicyQueryProfiles | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        profiles: str | Unset = UNSET
        if not isinstance(self.profiles, Unset):
            profiles = self.profiles

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if profiles is not UNSET:
            field_dict["profiles"] = profiles

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _profiles = d.pop("profiles", UNSET)
        profiles: GetRoamingPolicyQueryProfiles | Unset
        if isinstance(_profiles, Unset):
            profiles = UNSET
        else:
            profiles = check_get_roaming_policy_query_profiles(_profiles)

        get_roaming_policy_query = cls(
            profiles=profiles,
        )

        get_roaming_policy_query.additional_properties = d
        return get_roaming_policy_query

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
