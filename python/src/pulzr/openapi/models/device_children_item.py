from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceChildrenItem")


@_attrs_define
class DeviceChildrenItem:
    """
    Attributes:
        dev_eui (str | Unset):
        name (None | str | Unset):
        mac (str | Unset):
        last_seen (datetime.datetime | None | Unset):
        last_relayed (datetime.datetime | None | Unset): The last reading this device carried.
    """

    dev_eui: str | Unset = UNSET
    name: None | str | Unset = UNSET
    mac: str | Unset = UNSET
    last_seen: datetime.datetime | None | Unset = UNSET
    last_relayed: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        mac = self.mac

        last_seen: None | str | Unset
        if isinstance(self.last_seen, Unset):
            last_seen = UNSET
        elif isinstance(self.last_seen, datetime.datetime):
            last_seen = self.last_seen.isoformat()
        else:
            last_seen = self.last_seen

        last_relayed: None | str | Unset
        if isinstance(self.last_relayed, Unset):
            last_relayed = UNSET
        elif isinstance(self.last_relayed, datetime.datetime):
            last_relayed = self.last_relayed.isoformat()
        else:
            last_relayed = self.last_relayed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if name is not UNSET:
            field_dict["name"] = name
        if mac is not UNSET:
            field_dict["mac"] = mac
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if last_relayed is not UNSET:
            field_dict["lastRelayed"] = last_relayed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        mac = d.pop("mac", UNSET)

        def _parse_last_seen(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_seen = _parse_last_seen(d.pop("lastSeen", UNSET))

        def _parse_last_relayed(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_relayed_type_0 = datetime.datetime.fromisoformat(data)

                return last_relayed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_relayed = _parse_last_relayed(d.pop("lastRelayed", UNSET))

        device_children_item = cls(
            dev_eui=dev_eui,
            name=name,
            mac=mac,
            last_seen=last_seen,
            last_relayed=last_relayed,
        )

        device_children_item.additional_properties = d
        return device_children_item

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
