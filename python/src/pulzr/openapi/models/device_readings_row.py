from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_readings_row_data import DeviceReadingsRowData
    from ..models.device_readings_row_readings import DeviceReadingsRowReadings


T = TypeVar("T", bound="DeviceReadingsRow")


@_attrs_define
class DeviceReadingsRow:
    """
    Attributes:
        time (datetime.datetime):
        readings (DeviceReadingsRowReadings):
        data (DeviceReadingsRowData): The decoded object as stored.
    """

    time: datetime.datetime
    readings: DeviceReadingsRowReadings
    data: DeviceReadingsRowData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time.isoformat()

        readings = self.readings.to_dict()

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "time": time,
                "readings": readings,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_readings_row_data import DeviceReadingsRowData  # noqa: PLC0415
        from ..models.device_readings_row_readings import DeviceReadingsRowReadings  # noqa: PLC0415

        d = dict(src_dict)
        time = datetime.datetime.fromisoformat(d.pop("time"))

        readings = DeviceReadingsRowReadings.from_dict(d.pop("readings"))

        data = DeviceReadingsRowData.from_dict(d.pop("data"))

        device_readings_row = cls(
            time=time,
            readings=readings,
            data=data,
        )

        device_readings_row.additional_properties = d
        return device_readings_row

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
