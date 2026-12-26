from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CountDevicesByTypeResponseResultItem")


@_attrs_define
class CountDevicesByTypeResponseResultItem:
    """
    Attributes:
        device_type_id (UUID):
        devices (int):
        elsewhere (int): Of those, the devices in other organizations (a type this organization owns, used by others).
        orgs (int): How many other organizations those are in.
    """

    device_type_id: UUID
    devices: int
    elsewhere: int
    orgs: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_type_id = str(self.device_type_id)

        devices = self.devices

        elsewhere = self.elsewhere

        orgs = self.orgs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deviceTypeId": device_type_id,
                "devices": devices,
                "elsewhere": elsewhere,
                "orgs": orgs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device_type_id = UUID(d.pop("deviceTypeId"))

        devices = d.pop("devices")

        elsewhere = d.pop("elsewhere")

        orgs = d.pop("orgs")

        count_devices_by_type_response_result_item = cls(
            device_type_id=device_type_id,
            devices=devices,
            elsewhere=elsewhere,
            orgs=orgs,
        )

        count_devices_by_type_response_result_item.additional_properties = d
        return count_devices_by_type_response_result_item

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
