from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_type_grant_list_result_item_level import (
    DeviceTypeGrantListResultItemLevel,
    check_device_type_grant_list_result_item_level,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceTypeGrantListResultItem")


@_attrs_define
class DeviceTypeGrantListResultItem:
    """
    Attributes:
        org (str): Organization alias, `tree:<alias>`, or `*` for every organization.
        level (DeviceTypeGrantListResultItemLevel):
        tree (bool | Unset): The grant is to the organization and its sub-orgs.
        name (None | str | Unset):
        granted_by (None | str | Unset):
        granted_at (datetime.datetime | Unset):
    """

    org: str
    level: DeviceTypeGrantListResultItemLevel
    tree: bool | Unset = UNSET
    name: None | str | Unset = UNSET
    granted_by: None | str | Unset = UNSET
    granted_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        org = self.org

        level: str = self.level

        tree = self.tree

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
                "org": org,
                "level": level,
            }
        )
        if tree is not UNSET:
            field_dict["tree"] = tree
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
        org = d.pop("org")

        level = check_device_type_grant_list_result_item_level(d.pop("level"))

        tree = d.pop("tree", UNSET)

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

        device_type_grant_list_result_item = cls(
            org=org,
            level=level,
            tree=tree,
            name=name,
            granted_by=granted_by,
            granted_at=granted_at,
        )

        device_type_grant_list_result_item.additional_properties = d
        return device_type_grant_list_result_item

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
