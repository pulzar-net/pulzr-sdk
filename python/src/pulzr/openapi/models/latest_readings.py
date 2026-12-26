from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_type_ref import DeviceTypeRef
    from ..models.latest_readings_reading_times import LatestReadingsReadingTimes
    from ..models.latest_readings_readings import LatestReadingsReadings
    from ..models.latest_readings_units import LatestReadingsUnits
    from ..models.position import Position


T = TypeVar("T", bound="LatestReadings")


@_attrs_define
class LatestReadings:
    """
    Attributes:
        dev_eui (str):
        name (None | str):
        application_id (None | str):
        device_type (DeviceTypeRef | None):
        last_seen (datetime.datetime):
        readings (LatestReadingsReadings): By key (`quantity` or `quantity.channel`).
        reading_times (LatestReadingsReadingTimes):
        units (LatestReadingsUnits):
        reports (list[str]): Keys the device type can report.
        location (None | Position):
    """

    dev_eui: str
    name: None | str
    application_id: None | str
    device_type: DeviceTypeRef | None
    last_seen: datetime.datetime
    readings: LatestReadingsReadings
    reading_times: LatestReadingsReadingTimes
    units: LatestReadingsUnits
    reports: list[str]
    location: None | Position
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_type_ref import DeviceTypeRef  # noqa: PLC0415
        from ..models.position import Position  # noqa: PLC0415

        dev_eui = self.dev_eui

        name: None | str
        name = self.name

        application_id: None | str
        application_id = self.application_id

        device_type: dict[str, Any] | None
        if isinstance(self.device_type, DeviceTypeRef):
            device_type = self.device_type.to_dict()
        else:
            device_type = self.device_type

        last_seen = self.last_seen.isoformat()

        readings = self.readings.to_dict()

        reading_times = self.reading_times.to_dict()

        units = self.units.to_dict()

        reports = self.reports

        location: dict[str, Any] | None
        if isinstance(self.location, Position):
            location = self.location.to_dict()
        else:
            location = self.location

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "name": name,
                "applicationId": application_id,
                "deviceType": device_type,
                "lastSeen": last_seen,
                "readings": readings,
                "readingTimes": reading_times,
                "units": units,
                "reports": reports,
                "location": location,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_type_ref import DeviceTypeRef  # noqa: PLC0415
        from ..models.latest_readings_reading_times import LatestReadingsReadingTimes  # noqa: PLC0415
        from ..models.latest_readings_readings import LatestReadingsReadings  # noqa: PLC0415
        from ..models.latest_readings_units import LatestReadingsUnits  # noqa: PLC0415
        from ..models.position import Position  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_application_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        application_id = _parse_application_id(d.pop("applicationId"))

        def _parse_device_type(data: object) -> DeviceTypeRef | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                device_type_type_0 = DeviceTypeRef.from_dict(data)

                return device_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceTypeRef | None, data)

        device_type = _parse_device_type(d.pop("deviceType"))

        last_seen = datetime.datetime.fromisoformat(d.pop("lastSeen"))

        readings = LatestReadingsReadings.from_dict(d.pop("readings"))

        reading_times = LatestReadingsReadingTimes.from_dict(d.pop("readingTimes"))

        units = LatestReadingsUnits.from_dict(d.pop("units"))

        reports = cast(list[str], d.pop("reports"))

        def _parse_location(data: object) -> None | Position:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_type_0 = Position.from_dict(data)

                return location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Position, data)

        location = _parse_location(d.pop("location"))

        latest_readings = cls(
            dev_eui=dev_eui,
            name=name,
            application_id=application_id,
            device_type=device_type,
            last_seen=last_seen,
            readings=readings,
            reading_times=reading_times,
            units=units,
            reports=reports,
            location=location,
        )

        latest_readings.additional_properties = d
        return latest_readings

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
