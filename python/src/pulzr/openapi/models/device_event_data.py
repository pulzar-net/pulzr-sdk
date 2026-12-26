from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_event_data_severity import (
    DeviceEventDataSeverity,
    check_device_event_data_severity,
)

if TYPE_CHECKING:
    from ..models.device_event_data_data import DeviceEventDataData
    from ..models.event_device import EventDevice


T = TypeVar("T", bound="DeviceEventData")


@_attrs_define
class DeviceEventData:
    """An IP device reported something that happened: an alarm, a stage change, a button.

    Attributes:
        device (EventDevice): `data.device` in every device event. Any field but `devEui` may be null when it was not
            known at the time.
        name (str):
        severity (DeviceEventDataSeverity):
        at (datetime.datetime):
        data (DeviceEventDataData):
    """

    device: EventDevice
    name: str
    severity: DeviceEventDataSeverity
    at: datetime.datetime
    data: DeviceEventDataData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device.to_dict()

        name = self.name

        severity: str = self.severity

        at = self.at.isoformat()

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "name": name,
                "severity": severity,
                "at": at,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_event_data_data import DeviceEventDataData  # noqa: PLC0415
        from ..models.event_device import EventDevice  # noqa: PLC0415

        d = dict(src_dict)
        device = EventDevice.from_dict(d.pop("device"))

        name = d.pop("name")

        severity = check_device_event_data_severity(d.pop("severity"))

        at = datetime.datetime.fromisoformat(d.pop("at"))

        data = DeviceEventDataData.from_dict(d.pop("data"))

        device_event_data = cls(
            device=device,
            name=name,
            severity=severity,
            at=at,
            data=data,
        )

        device_event_data.additional_properties = d
        return device_event_data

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
