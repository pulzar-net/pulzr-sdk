from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceSummary")


@_attrs_define
class DeviceSummary:
    """
    Attributes:
        dev_eui (str):
        name (None | str):
        last_seen (datetime.datetime):
        uplinks (int): In the last 30 days.
        org_alias (str | Unset): A managed sub-org's device, on a type's list (`deviceTypeId`): the org it is in. Absent
            for the active org's own.
        org_name (str | Unset):
    """

    dev_eui: str
    name: None | str
    last_seen: datetime.datetime
    uplinks: int
    org_alias: str | Unset = UNSET
    org_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name: None | str
        name = self.name

        last_seen = self.last_seen.isoformat()

        uplinks = self.uplinks

        org_alias = self.org_alias

        org_name = self.org_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "name": name,
                "lastSeen": last_seen,
                "uplinks": uplinks,
            }
        )
        if org_alias is not UNSET:
            field_dict["orgAlias"] = org_alias
        if org_name is not UNSET:
            field_dict["orgName"] = org_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        last_seen = datetime.datetime.fromisoformat(d.pop("lastSeen"))

        uplinks = d.pop("uplinks")

        org_alias = d.pop("orgAlias", UNSET)

        org_name = d.pop("orgName", UNSET)

        device_summary = cls(
            dev_eui=dev_eui,
            name=name,
            last_seen=last_seen,
            uplinks=uplinks,
            org_alias=org_alias,
            org_name=org_name,
        )

        device_summary.additional_properties = d
        return device_summary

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
