from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.packet_data import PacketData


T = TypeVar("T", bound="Packet")


@_attrs_define
class Packet:
    """
    Attributes:
        time (datetime.datetime):
        dev_eui (str):
        device_name (None | str):
        gateway_id (None | str):
        gateway_name (None | str):
        f_port (int | None):
        seq (int | None): The sender's sequence number: a LoRaWAN uplink's frame counter, another radio's own counter,
            or null.
        rssi (int | None):
        snr (float | None):
        size (int | None): Bytes.
        raw (None | str): Base64 of the payload as received.
        data (PacketData): The decoded object.
    """

    time: datetime.datetime
    dev_eui: str
    device_name: None | str
    gateway_id: None | str
    gateway_name: None | str
    f_port: int | None
    seq: int | None
    rssi: int | None
    snr: float | None
    size: int | None
    raw: None | str
    data: PacketData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time.isoformat()

        dev_eui = self.dev_eui

        device_name: None | str
        device_name = self.device_name

        gateway_id: None | str
        gateway_id = self.gateway_id

        gateway_name: None | str
        gateway_name = self.gateway_name

        f_port: int | None
        f_port = self.f_port

        seq: int | None
        seq = self.seq

        rssi: int | None
        rssi = self.rssi

        snr: float | None
        snr = self.snr

        size: int | None
        size = self.size

        raw: None | str
        raw = self.raw

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "time": time,
                "devEui": dev_eui,
                "deviceName": device_name,
                "gatewayId": gateway_id,
                "gatewayName": gateway_name,
                "fPort": f_port,
                "seq": seq,
                "rssi": rssi,
                "snr": snr,
                "size": size,
                "raw": raw,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.packet_data import PacketData  # noqa: PLC0415

        d = dict(src_dict)
        time = datetime.datetime.fromisoformat(d.pop("time"))

        dev_eui = d.pop("devEui")

        def _parse_device_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        device_name = _parse_device_name(d.pop("deviceName"))

        def _parse_gateway_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId"))

        def _parse_gateway_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gateway_name = _parse_gateway_name(d.pop("gatewayName"))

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

        def _parse_rssi(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        rssi = _parse_rssi(d.pop("rssi"))

        def _parse_snr(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        snr = _parse_snr(d.pop("snr"))

        def _parse_size(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        size = _parse_size(d.pop("size"))

        def _parse_raw(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        raw = _parse_raw(d.pop("raw"))

        data = PacketData.from_dict(d.pop("data"))

        packet = cls(
            time=time,
            dev_eui=dev_eui,
            device_name=device_name,
            gateway_id=gateway_id,
            gateway_name=gateway_name,
            f_port=f_port,
            seq=seq,
            rssi=rssi,
            snr=snr,
            size=size,
            raw=raw,
            data=data,
        )

        packet.additional_properties = d
        return packet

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
