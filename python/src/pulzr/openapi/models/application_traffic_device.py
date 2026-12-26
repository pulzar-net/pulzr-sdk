from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ApplicationTrafficDevice")


@_attrs_define
class ApplicationTrafficDevice:
    """
    Attributes:
        dev_eui (str):
        name (None | str):
        uplinks (int):
        per_hour (float):
        last_seen (datetime.datetime):
    """

    dev_eui: str
    name: None | str
    uplinks: int
    per_hour: float
    last_seen: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name: None | str
        name = self.name

        uplinks = self.uplinks

        per_hour = self.per_hour

        last_seen = self.last_seen.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "name": name,
                "uplinks": uplinks,
                "perHour": per_hour,
                "lastSeen": last_seen,
            }
        )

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

        uplinks = d.pop("uplinks")

        per_hour = d.pop("perHour")

        last_seen = datetime.datetime.fromisoformat(d.pop("lastSeen"))

        application_traffic_device = cls(
            dev_eui=dev_eui,
            name=name,
            uplinks=uplinks,
            per_hour=per_hour,
            last_seen=last_seen,
        )

        application_traffic_device.additional_properties = d
        return application_traffic_device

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
