from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UplinkReceivedDataRadio")


@_attrs_define
class UplinkReceivedDataRadio:
    """From the strongest gateway.

    Attributes:
        rssi (float | None):
        snr (float | None):
        gateway_id (None | str):
        gateway_count (int):
    """

    rssi: float | None
    snr: float | None
    gateway_id: None | str
    gateway_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rssi: float | None
        rssi = self.rssi

        snr: float | None
        snr = self.snr

        gateway_id: None | str
        gateway_id = self.gateway_id

        gateway_count = self.gateway_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rssi": rssi,
                "snr": snr,
                "gatewayId": gateway_id,
                "gatewayCount": gateway_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_rssi(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        rssi = _parse_rssi(d.pop("rssi"))

        def _parse_snr(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        snr = _parse_snr(d.pop("snr"))

        def _parse_gateway_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId"))

        gateway_count = d.pop("gatewayCount")

        uplink_received_data_radio = cls(
            rssi=rssi,
            snr=snr,
            gateway_id=gateway_id,
            gateway_count=gateway_count,
        )

        uplink_received_data_radio.additional_properties = d
        return uplink_received_data_radio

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
