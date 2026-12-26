from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.live_device_device_type import LiveDeviceDeviceType
    from ..models.live_device_kpi import LiveDeviceKpi
    from ..models.live_device_radio import LiveDeviceRadio
    from ..models.position import Position


T = TypeVar("T", bound="LiveDevice")


@_attrs_define
class LiveDevice:
    """
    Attributes:
        dev_eui (str):
        name (None | str):
        last_seen (datetime.datetime):
        location (None | Position):
        device_type (LiveDeviceDeviceType | None):
        radio (LiveDeviceRadio):
        kpis (list[LiveDeviceKpi]):
    """

    dev_eui: str
    name: None | str
    last_seen: datetime.datetime
    location: None | Position
    device_type: LiveDeviceDeviceType | None
    radio: LiveDeviceRadio
    kpis: list[LiveDeviceKpi]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.live_device_device_type import LiveDeviceDeviceType  # noqa: PLC0415
        from ..models.position import Position  # noqa: PLC0415

        dev_eui = self.dev_eui

        name: None | str
        name = self.name

        last_seen = self.last_seen.isoformat()

        location: dict[str, Any] | None
        if isinstance(self.location, Position):
            location = self.location.to_dict()
        else:
            location = self.location

        device_type: dict[str, Any] | None
        if isinstance(self.device_type, LiveDeviceDeviceType):
            device_type = self.device_type.to_dict()
        else:
            device_type = self.device_type

        radio = self.radio.to_dict()

        kpis = []
        for kpis_item_data in self.kpis:
            kpis_item = kpis_item_data.to_dict()
            kpis.append(kpis_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "name": name,
                "lastSeen": last_seen,
                "location": location,
                "deviceType": device_type,
                "radio": radio,
                "kpis": kpis,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_device_device_type import LiveDeviceDeviceType  # noqa: PLC0415
        from ..models.live_device_kpi import LiveDeviceKpi  # noqa: PLC0415
        from ..models.live_device_radio import LiveDeviceRadio  # noqa: PLC0415
        from ..models.position import Position  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        last_seen = datetime.datetime.fromisoformat(d.pop("lastSeen"))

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

        def _parse_device_type(data: object) -> LiveDeviceDeviceType | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                device_type_type_0 = LiveDeviceDeviceType.from_dict(data)

                return device_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LiveDeviceDeviceType | None, data)

        device_type = _parse_device_type(d.pop("deviceType"))

        radio = LiveDeviceRadio.from_dict(d.pop("radio"))

        kpis = []
        _kpis = d.pop("kpis")
        for kpis_item_data in _kpis:
            kpis_item = LiveDeviceKpi.from_dict(kpis_item_data)

            kpis.append(kpis_item)

        live_device = cls(
            dev_eui=dev_eui,
            name=name,
            last_seen=last_seen,
            location=location,
            device_type=device_type,
            radio=radio,
            kpis=kpis,
        )

        live_device.additional_properties = d
        return live_device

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
