from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGatewayDevicesResponseResultItem")


@_attrs_define
class GetGatewayDevicesResponseResultItem:
    """
    Attributes:
        dev_eui (str | Unset):
        name (None | str | Unset):
        packets (int | Unset):
        last_heard (datetime.datetime | Unset):
        best_rssi (int | None | Unset):
        best_snr (float | None | Unset):
    """

    dev_eui: str | Unset = UNSET
    name: None | str | Unset = UNSET
    packets: int | Unset = UNSET
    last_heard: datetime.datetime | Unset = UNSET
    best_rssi: int | None | Unset = UNSET
    best_snr: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        packets = self.packets

        last_heard: str | Unset = UNSET
        if not isinstance(self.last_heard, Unset):
            last_heard = self.last_heard.isoformat()

        best_rssi: int | None | Unset
        if isinstance(self.best_rssi, Unset):
            best_rssi = UNSET
        else:
            best_rssi = self.best_rssi

        best_snr: float | None | Unset
        if isinstance(self.best_snr, Unset):
            best_snr = UNSET
        else:
            best_snr = self.best_snr

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if name is not UNSET:
            field_dict["name"] = name
        if packets is not UNSET:
            field_dict["packets"] = packets
        if last_heard is not UNSET:
            field_dict["lastHeard"] = last_heard
        if best_rssi is not UNSET:
            field_dict["bestRssi"] = best_rssi
        if best_snr is not UNSET:
            field_dict["bestSnr"] = best_snr

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        packets = d.pop("packets", UNSET)

        _last_heard = d.pop("lastHeard", UNSET)
        last_heard: datetime.datetime | Unset
        if isinstance(_last_heard, Unset):
            last_heard = UNSET
        else:
            last_heard = datetime.datetime.fromisoformat(_last_heard)

        def _parse_best_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        best_rssi = _parse_best_rssi(d.pop("bestRssi", UNSET))

        def _parse_best_snr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        best_snr = _parse_best_snr(d.pop("bestSnr", UNSET))

        get_gateway_devices_response_result_item = cls(
            dev_eui=dev_eui,
            name=name,
            packets=packets,
            last_heard=last_heard,
            best_rssi=best_rssi,
            best_snr=best_snr,
        )

        get_gateway_devices_response_result_item.additional_properties = d
        return get_gateway_devices_response_result_item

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
