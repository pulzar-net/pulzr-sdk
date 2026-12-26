from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.event_device import EventDevice
    from ..models.event_reading import EventReading
    from ..models.uplink_received_data_fields import UplinkReceivedDataFields
    from ..models.uplink_received_data_radio import UplinkReceivedDataRadio


T = TypeVar("T", bound="UplinkReceivedData")


@_attrs_define
class UplinkReceivedData:
    """
    Attributes:
        device (EventDevice): `data.device` in every device event. Any field but `devEui` may be null when it was not
            known at the time.
        readings (list[EventReading]):
        fields (UplinkReceivedDataFields): The codec's output as decoded.
        radio (UplinkReceivedDataRadio): From the strongest gateway.
        f_port (int | None):
        seq (int | None): The sender's sequence number: a LoRaWAN uplink's frame counter, another radio's own counter,
            or null.
        time (datetime.datetime | None):
    """

    device: EventDevice
    readings: list[EventReading]
    fields: UplinkReceivedDataFields
    radio: UplinkReceivedDataRadio
    f_port: int | None
    seq: int | None
    time: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device.to_dict()

        readings = []
        for readings_item_data in self.readings:
            readings_item = readings_item_data.to_dict()
            readings.append(readings_item)

        fields = self.fields.to_dict()

        radio = self.radio.to_dict()

        f_port: int | None
        f_port = self.f_port

        seq: int | None
        seq = self.seq

        time: None | str
        if isinstance(self.time, datetime.datetime):
            time = self.time.isoformat()
        else:
            time = self.time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "readings": readings,
                "fields": fields,
                "radio": radio,
                "fPort": f_port,
                "seq": seq,
                "time": time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_device import EventDevice  # noqa: PLC0415
        from ..models.event_reading import EventReading  # noqa: PLC0415
        from ..models.uplink_received_data_fields import UplinkReceivedDataFields  # noqa: PLC0415
        from ..models.uplink_received_data_radio import UplinkReceivedDataRadio  # noqa: PLC0415

        d = dict(src_dict)
        device = EventDevice.from_dict(d.pop("device"))

        readings = []
        _readings = d.pop("readings")
        for readings_item_data in _readings:
            readings_item = EventReading.from_dict(readings_item_data)

            readings.append(readings_item)

        fields = UplinkReceivedDataFields.from_dict(d.pop("fields"))

        radio = UplinkReceivedDataRadio.from_dict(d.pop("radio"))

        def _parse_f_port(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        f_port = _parse_f_port(d.pop("fPort"))

        def _parse_seq(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        seq = _parse_seq(d.pop("seq"))

        def _parse_time(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_type_0 = datetime.datetime.fromisoformat(data)

                return time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        time = _parse_time(d.pop("time"))

        uplink_received_data = cls(
            device=device,
            readings=readings,
            fields=fields,
            radio=radio,
            f_port=f_port,
            seq=seq,
            time=time,
        )

        uplink_received_data.additional_properties = d
        return uplink_received_data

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
