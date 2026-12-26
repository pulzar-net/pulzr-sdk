from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.application_traffic_device import ApplicationTrafficDevice
    from ..models.application_traffic_kind import ApplicationTrafficKind


T = TypeVar("T", bound="ApplicationTraffic")


@_attrs_define
class ApplicationTraffic:
    """
    Attributes:
        application_id (UUID):
        hours (int):
        uplinks (int):
        devices (list[ApplicationTrafficDevice]):
        kinds (list[ApplicationTrafficKind]):
    """

    application_id: UUID
    hours: int
    uplinks: int
    devices: list[ApplicationTrafficDevice]
    kinds: list[ApplicationTrafficKind]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        application_id = str(self.application_id)

        hours = self.hours

        uplinks = self.uplinks

        devices = []
        for devices_item_data in self.devices:
            devices_item = devices_item_data.to_dict()
            devices.append(devices_item)

        kinds = []
        for kinds_item_data in self.kinds:
            kinds_item = kinds_item_data.to_dict()
            kinds.append(kinds_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "applicationId": application_id,
                "hours": hours,
                "uplinks": uplinks,
                "devices": devices,
                "kinds": kinds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.application_traffic_device import ApplicationTrafficDevice  # noqa: PLC0415
        from ..models.application_traffic_kind import ApplicationTrafficKind  # noqa: PLC0415

        d = dict(src_dict)
        application_id = UUID(d.pop("applicationId"))

        hours = d.pop("hours")

        uplinks = d.pop("uplinks")

        devices = []
        _devices = d.pop("devices")
        for devices_item_data in _devices:
            devices_item = ApplicationTrafficDevice.from_dict(devices_item_data)

            devices.append(devices_item)

        kinds = []
        _kinds = d.pop("kinds")
        for kinds_item_data in _kinds:
            kinds_item = ApplicationTrafficKind.from_dict(kinds_item_data)

            kinds.append(kinds_item)

        application_traffic = cls(
            application_id=application_id,
            hours=hours,
            uplinks=uplinks,
            devices=devices,
            kinds=kinds,
        )

        application_traffic.additional_properties = d
        return application_traffic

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
