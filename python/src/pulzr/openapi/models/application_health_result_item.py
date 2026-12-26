from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.interval_basis import IntervalBasis, check_interval_basis

T = TypeVar("T", bound="ApplicationHealthResultItem")


@_attrs_define
class ApplicationHealthResultItem:
    """
    Attributes:
        offline_after_minutes (int):
        report_interval_seconds (int | None):
        interval_basis (IntervalBasis): Where the threshold came from: an interval set on the device, one
            estimated from two weeks of uplinks, or, with neither, the
            `offlineAfterMinutes` set on the device, its type's in this org, or
            the deployment default.
        dev_eui (str):
        name (None | str):
        last_seen (datetime.datetime):
        rssi (int | None):
        snr (float | None):
        online (bool):
    """

    offline_after_minutes: int
    report_interval_seconds: int | None
    interval_basis: IntervalBasis
    dev_eui: str
    name: None | str
    last_seen: datetime.datetime
    rssi: int | None
    snr: float | None
    online: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offline_after_minutes = self.offline_after_minutes

        report_interval_seconds: int | None
        report_interval_seconds = self.report_interval_seconds

        interval_basis: str = self.interval_basis

        dev_eui = self.dev_eui

        name: None | str
        name = self.name

        last_seen = self.last_seen.isoformat()

        rssi: int | None
        rssi = self.rssi

        snr: float | None
        snr = self.snr

        online = self.online

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offlineAfterMinutes": offline_after_minutes,
                "reportIntervalSeconds": report_interval_seconds,
                "intervalBasis": interval_basis,
                "devEui": dev_eui,
                "name": name,
                "lastSeen": last_seen,
                "rssi": rssi,
                "snr": snr,
                "online": online,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offline_after_minutes = d.pop("offlineAfterMinutes")

        def _parse_report_interval_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        report_interval_seconds = _parse_report_interval_seconds(
            d.pop("reportIntervalSeconds")
        )

        interval_basis = check_interval_basis(d.pop("intervalBasis"))

        dev_eui = d.pop("devEui")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        last_seen = datetime.datetime.fromisoformat(d.pop("lastSeen"))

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

        online = d.pop("online")

        application_health_result_item = cls(
            offline_after_minutes=offline_after_minutes,
            report_interval_seconds=report_interval_seconds,
            interval_basis=interval_basis,
            dev_eui=dev_eui,
            name=name,
            last_seen=last_seen,
            rssi=rssi,
            snr=snr,
            online=online,
        )

        application_health_result_item.additional_properties = d
        return application_health_result_item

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
