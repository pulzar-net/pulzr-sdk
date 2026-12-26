from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AddonUnlock")


@_attrs_define
class AddonUnlock:
    """
    Attributes:
        deny (list[str]):
        gateway_keeps_its_own (list[str]): What the gateway's own lock still denies.
    """

    deny: list[str]
    gateway_keeps_its_own: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deny = self.deny

        gateway_keeps_its_own = self.gateway_keeps_its_own

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deny": deny,
                "gatewayKeepsItsOwn": gateway_keeps_its_own,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deny = cast(list[str], d.pop("deny"))

        gateway_keeps_its_own = cast(list[str], d.pop("gatewayKeepsItsOwn"))

        addon_unlock = cls(
            deny=deny,
            gateway_keeps_its_own=gateway_keeps_its_own,
        )

        addon_unlock.additional_properties = d
        return addon_unlock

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
