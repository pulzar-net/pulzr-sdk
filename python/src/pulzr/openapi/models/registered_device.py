from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.registered_device_transport import (
    RegisteredDeviceTransport,
    check_registered_device_transport,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RegisteredDevice")


@_attrs_define
class RegisteredDevice:
    """
    Attributes:
        dev_eui (str):
        transport (RegisteredDeviceTransport):
        name (str):
        description (str):
        bound_space (None | str):
        last_seen_at (datetime.datetime | None):
        mac (str | Unset): Bluetooth only.
        device_profile_id (None | str | Unset): LoRaWAN only.
        device_type_id (str | Unset): Bluetooth only.
    """

    dev_eui: str
    transport: RegisteredDeviceTransport
    name: str
    description: str
    bound_space: None | str
    last_seen_at: datetime.datetime | None
    mac: str | Unset = UNSET
    device_profile_id: None | str | Unset = UNSET
    device_type_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        transport: str = self.transport

        name = self.name

        description = self.description

        bound_space: None | str
        bound_space = self.bound_space

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = self.last_seen_at.isoformat()
        else:
            last_seen_at = self.last_seen_at

        mac = self.mac

        device_profile_id: None | str | Unset
        if isinstance(self.device_profile_id, Unset):
            device_profile_id = UNSET
        else:
            device_profile_id = self.device_profile_id

        device_type_id = self.device_type_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "transport": transport,
                "name": name,
                "description": description,
                "boundSpace": bound_space,
                "lastSeenAt": last_seen_at,
            }
        )
        if mac is not UNSET:
            field_dict["mac"] = mac
        if device_profile_id is not UNSET:
            field_dict["deviceProfileId"] = device_profile_id
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        transport = check_registered_device_transport(d.pop("transport"))

        name = d.pop("name")

        description = d.pop("description")

        def _parse_bound_space(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        bound_space = _parse_bound_space(d.pop("boundSpace"))

        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(d.pop("lastSeenAt"))

        mac = d.pop("mac", UNSET)

        def _parse_device_profile_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_profile_id = _parse_device_profile_id(d.pop("deviceProfileId", UNSET))

        device_type_id = d.pop("deviceTypeId", UNSET)

        registered_device = cls(
            dev_eui=dev_eui,
            transport=transport,
            name=name,
            description=description,
            bound_space=bound_space,
            last_seen_at=last_seen_at,
            mac=mac,
            device_profile_id=device_profile_id,
            device_type_id=device_type_id,
        )

        registered_device.additional_properties = d
        return registered_device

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
