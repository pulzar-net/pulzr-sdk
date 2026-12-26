from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExploreResultRow")


@_attrs_define
class ExploreResultRow:
    """
    Attributes:
        time (datetime.datetime | Unset):
        dev_eui (str | Unset):
        device (None | str | Unset): The device's name.
        f_port (int | None | Unset):
        seq (int | None | Unset): The sender's sequence number: a LoRaWAN uplink's frame counter, another radio's own
            counter, or null.
        rssi (int | None | Unset):
        snr (float | None | Unset):
        gateway_id (None | str | Unset):
    """

    time: datetime.datetime | Unset = UNSET
    dev_eui: str | Unset = UNSET
    device: None | str | Unset = UNSET
    f_port: int | None | Unset = UNSET
    seq: int | None | Unset = UNSET
    rssi: int | None | Unset = UNSET
    snr: float | None | Unset = UNSET
    gateway_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time: str | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = self.time.isoformat()

        dev_eui = self.dev_eui

        device: None | str | Unset
        if isinstance(self.device, Unset):
            device = UNSET
        else:
            device = self.device

        f_port: int | None | Unset
        if isinstance(self.f_port, Unset):
            f_port = UNSET
        else:
            f_port = self.f_port

        seq: int | None | Unset
        if isinstance(self.seq, Unset):
            seq = UNSET
        else:
            seq = self.seq

        rssi: int | None | Unset
        if isinstance(self.rssi, Unset):
            rssi = UNSET
        else:
            rssi = self.rssi

        snr: float | None | Unset
        if isinstance(self.snr, Unset):
            snr = UNSET
        else:
            snr = self.snr

        gateway_id: None | str | Unset
        if isinstance(self.gateway_id, Unset):
            gateway_id = UNSET
        else:
            gateway_id = self.gateway_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if device is not UNSET:
            field_dict["device"] = device
        if f_port is not UNSET:
            field_dict["fPort"] = f_port
        if seq is not UNSET:
            field_dict["seq"] = seq
        if rssi is not UNSET:
            field_dict["rssi"] = rssi
        if snr is not UNSET:
            field_dict["snr"] = snr
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _time = d.pop("time", UNSET)
        time: datetime.datetime | Unset
        if isinstance(_time, Unset):
            time = UNSET
        else:
            time = datetime.datetime.fromisoformat(_time)

        dev_eui = d.pop("devEui", UNSET)

        def _parse_device(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device = _parse_device(d.pop("device", UNSET))

        def _parse_f_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        f_port = _parse_f_port(d.pop("fPort", UNSET))

        def _parse_seq(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        seq = _parse_seq(d.pop("seq", UNSET))

        def _parse_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rssi = _parse_rssi(d.pop("rssi", UNSET))

        def _parse_snr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        snr = _parse_snr(d.pop("snr", UNSET))

        def _parse_gateway_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId", UNSET))

        explore_result_row = cls(
            time=time,
            dev_eui=dev_eui,
            device=device,
            f_port=f_port,
            seq=seq,
            rssi=rssi,
            snr=snr,
            gateway_id=gateway_id,
        )

        explore_result_row.additional_properties = d
        return explore_result_row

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
