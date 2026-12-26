from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_heard_bluetooth_devices_response_result_item_device_read_type_0 import (
        ListHeardBluetoothDevicesResponseResultItemDeviceReadType0,
    )


T = TypeVar("T", bound="ListHeardBluetoothDevicesResponseResultItemDevice")


@_attrs_define
class ListHeardBluetoothDevicesResponseResultItemDevice:
    """
    Attributes:
        mac (str | Unset):
        dev_eui (str | Unset):
        last_heard (datetime.datetime | Unset):
        rssi (int | None | Unset):
        registered (bool | Unset):
        ours (bool | Unset):
        name (None | str | Unset):
        read (ListHeardBluetoothDevicesResponseResultItemDeviceReadType0 | None | Unset):
    """

    mac: str | Unset = UNSET
    dev_eui: str | Unset = UNSET
    last_heard: datetime.datetime | Unset = UNSET
    rssi: int | None | Unset = UNSET
    registered: bool | Unset = UNSET
    ours: bool | Unset = UNSET
    name: None | str | Unset = UNSET
    read: ListHeardBluetoothDevicesResponseResultItemDeviceReadType0 | None | Unset = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_heard_bluetooth_devices_response_result_item_device_read_type_0 import (
            ListHeardBluetoothDevicesResponseResultItemDeviceReadType0,  # noqa: PLC0415
        )

        mac = self.mac

        dev_eui = self.dev_eui

        last_heard: str | Unset = UNSET
        if not isinstance(self.last_heard, Unset):
            last_heard = self.last_heard.isoformat()

        rssi: int | None | Unset
        if isinstance(self.rssi, Unset):
            rssi = UNSET
        else:
            rssi = self.rssi

        registered = self.registered

        ours = self.ours

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        read: dict[str, Any] | None | Unset
        if isinstance(self.read, Unset):
            read = UNSET
        elif isinstance(
            self.read, ListHeardBluetoothDevicesResponseResultItemDeviceReadType0
        ):
            read = self.read.to_dict()
        else:
            read = self.read

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mac is not UNSET:
            field_dict["mac"] = mac
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if last_heard is not UNSET:
            field_dict["lastHeard"] = last_heard
        if rssi is not UNSET:
            field_dict["rssi"] = rssi
        if registered is not UNSET:
            field_dict["registered"] = registered
        if ours is not UNSET:
            field_dict["ours"] = ours
        if name is not UNSET:
            field_dict["name"] = name
        if read is not UNSET:
            field_dict["read"] = read

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_heard_bluetooth_devices_response_result_item_device_read_type_0 import (
            ListHeardBluetoothDevicesResponseResultItemDeviceReadType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        mac = d.pop("mac", UNSET)

        dev_eui = d.pop("devEui", UNSET)

        _last_heard = d.pop("lastHeard", UNSET)
        last_heard: datetime.datetime | Unset
        if isinstance(_last_heard, Unset):
            last_heard = UNSET
        else:
            last_heard = datetime.datetime.fromisoformat(_last_heard)

        def _parse_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rssi = _parse_rssi(d.pop("rssi", UNSET))

        registered = d.pop("registered", UNSET)

        ours = d.pop("ours", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_read(
            data: object,
        ) -> ListHeardBluetoothDevicesResponseResultItemDeviceReadType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                read_type_0 = ListHeardBluetoothDevicesResponseResultItemDeviceReadType0.from_dict(
                    data
                )

                return read_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListHeardBluetoothDevicesResponseResultItemDeviceReadType0
                | None
                | Unset,
                data,
            )

        read = _parse_read(d.pop("read", UNSET))

        list_heard_bluetooth_devices_response_result_item_device = cls(
            mac=mac,
            dev_eui=dev_eui,
            last_heard=last_heard,
            rssi=rssi,
            registered=registered,
            ours=ours,
            name=name,
            read=read,
        )

        list_heard_bluetooth_devices_response_result_item_device.additional_properties = d
        return list_heard_bluetooth_devices_response_result_item_device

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
