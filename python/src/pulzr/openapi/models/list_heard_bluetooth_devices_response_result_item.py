from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_heard_bluetooth_devices_response_result_item_device import (
        ListHeardBluetoothDevicesResponseResultItemDevice,
    )


T = TypeVar("T", bound="ListHeardBluetoothDevicesResponseResultItem")


@_attrs_define
class ListHeardBluetoothDevicesResponseResultItem:
    """
    Attributes:
        gateway_id (str | Unset):
        gateway_name (None | str | Unset):
        devices (list[ListHeardBluetoothDevicesResponseResultItemDevice] | Unset):
    """

    gateway_id: str | Unset = UNSET
    gateway_name: None | str | Unset = UNSET
    devices: list[ListHeardBluetoothDevicesResponseResultItemDevice] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        gateway_name: None | str | Unset
        if isinstance(self.gateway_name, Unset):
            gateway_name = UNSET
        else:
            gateway_name = self.gateway_name

        devices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = []
            for devices_item_data in self.devices:
                devices_item = devices_item_data.to_dict()
                devices.append(devices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if gateway_name is not UNSET:
            field_dict["gatewayName"] = gateway_name
        if devices is not UNSET:
            field_dict["devices"] = devices

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_heard_bluetooth_devices_response_result_item_device import (
            ListHeardBluetoothDevicesResponseResultItemDevice,  # noqa: PLC0415
        )

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        def _parse_gateway_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_name = _parse_gateway_name(d.pop("gatewayName", UNSET))

        _devices = d.pop("devices", UNSET)
        devices: list[ListHeardBluetoothDevicesResponseResultItemDevice] | Unset = UNSET
        if _devices is not UNSET:
            devices = []
            for devices_item_data in _devices:
                devices_item = (
                    ListHeardBluetoothDevicesResponseResultItemDevice.from_dict(
                        devices_item_data
                    )
                )

                devices.append(devices_item)

        list_heard_bluetooth_devices_response_result_item = cls(
            gateway_id=gateway_id,
            gateway_name=gateway_name,
            devices=devices,
        )

        list_heard_bluetooth_devices_response_result_item.additional_properties = d
        return list_heard_bluetooth_devices_response_result_item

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
