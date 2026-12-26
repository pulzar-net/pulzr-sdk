from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.catalog_count import CatalogCount
    from ..models.catalog_device import CatalogDevice


T = TypeVar("T", bound="CatalogDevices")


@_attrs_define
class CatalogDevices:
    """
    Attributes:
        counted_at (datetime.datetime):
        lorawan (CatalogCount):
        zigbee (CatalogCount):
        zwave (CatalogCount):
        devices (list[CatalogDevice]):
    """

    counted_at: datetime.datetime
    lorawan: CatalogCount
    zigbee: CatalogCount
    zwave: CatalogCount
    devices: list[CatalogDevice]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        counted_at = self.counted_at.isoformat()

        lorawan = self.lorawan.to_dict()

        zigbee = self.zigbee.to_dict()

        zwave = self.zwave.to_dict()

        devices = []
        for devices_item_data in self.devices:
            devices_item = devices_item_data.to_dict()
            devices.append(devices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "countedAt": counted_at,
                "lorawan": lorawan,
                "zigbee": zigbee,
                "zwave": zwave,
                "devices": devices,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.catalog_count import CatalogCount  # noqa: PLC0415
        from ..models.catalog_device import CatalogDevice  # noqa: PLC0415

        d = dict(src_dict)
        counted_at = datetime.datetime.fromisoformat(d.pop("countedAt"))

        lorawan = CatalogCount.from_dict(d.pop("lorawan"))

        zigbee = CatalogCount.from_dict(d.pop("zigbee"))

        zwave = CatalogCount.from_dict(d.pop("zwave"))

        devices = []
        _devices = d.pop("devices")
        for devices_item_data in _devices:
            devices_item = CatalogDevice.from_dict(devices_item_data)

            devices.append(devices_item)

        catalog_devices = cls(
            counted_at=counted_at,
            lorawan=lorawan,
            zigbee=zigbee,
            zwave=zwave,
            devices=devices,
        )

        catalog_devices.additional_properties = d
        return catalog_devices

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
