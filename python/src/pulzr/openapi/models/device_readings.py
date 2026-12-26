from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_readings_row import DeviceReadingsRow
    from ..models.device_type_ref import DeviceTypeRef
    from ..models.reading import Reading


T = TypeVar("T", bound="DeviceReadings")


@_attrs_define
class DeviceReadings:
    """
    Attributes:
        dev_eui (str):
        name (None | str):
        device_type (DeviceTypeRef | None):
        from_ (datetime.datetime):
        to (datetime.datetime):
        readings (list[Reading]):
        rows (list[DeviceReadingsRow]):
    """

    dev_eui: str
    name: None | str
    device_type: DeviceTypeRef | None
    from_: datetime.datetime
    to: datetime.datetime
    readings: list[Reading]
    rows: list[DeviceReadingsRow]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_type_ref import DeviceTypeRef  # noqa: PLC0415

        dev_eui = self.dev_eui

        name: None | str
        name = self.name

        device_type: dict[str, Any] | None
        if isinstance(self.device_type, DeviceTypeRef):
            device_type = self.device_type.to_dict()
        else:
            device_type = self.device_type

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        readings = []
        for readings_item_data in self.readings:
            readings_item = readings_item_data.to_dict()
            readings.append(readings_item)

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "name": name,
                "deviceType": device_type,
                "from": from_,
                "to": to,
                "readings": readings,
                "rows": rows,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_readings_row import DeviceReadingsRow  # noqa: PLC0415
        from ..models.device_type_ref import DeviceTypeRef  # noqa: PLC0415
        from ..models.reading import Reading  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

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

        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        to = datetime.datetime.fromisoformat(d.pop("to"))

        readings = []
        _readings = d.pop("readings")
        for readings_item_data in _readings:
            readings_item = Reading.from_dict(readings_item_data)

            readings.append(readings_item)

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = DeviceReadingsRow.from_dict(rows_item_data)

            rows.append(rows_item)

        device_readings = cls(
            dev_eui=dev_eui,
            name=name,
            device_type=device_type,
            from_=from_,
            to=to,
            readings=readings,
            rows=rows,
        )

        device_readings.additional_properties = d
        return device_readings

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
