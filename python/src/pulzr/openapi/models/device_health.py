from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.interval_basis import IntervalBasis, check_interval_basis

T = TypeVar("T", bound="DeviceHealth")


@_attrs_define
class DeviceHealth:
    """
    Attributes:
        dev_eui (str):
        name (None | str):
        last_seen (datetime.datetime):
        offline_after_minutes (int): This device's threshold.
        report_interval_seconds (int | None): Set on the device, or estimated from its uplinks; null when neither.
        interval_basis (IntervalBasis): Where the threshold came from: an interval set on the device, one
            estimated from two weeks of uplinks, or, with neither, the
            `offlineAfterMinutes` set on the device, its type's in this org, or
            the deployment default.
        online (bool):
        rssi (int | None):
        snr (float | None):
        application_id (None | str):
    """

    dev_eui: str
    name: None | str
    last_seen: datetime.datetime
    offline_after_minutes: int
    report_interval_seconds: int | None
    interval_basis: IntervalBasis
    online: bool
    rssi: int | None
    snr: float | None
    application_id: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name: None | str
        name = self.name

        last_seen = self.last_seen.isoformat()

        offline_after_minutes = self.offline_after_minutes

        report_interval_seconds: int | None
        report_interval_seconds = self.report_interval_seconds

        interval_basis: str = self.interval_basis

        online = self.online

        rssi: int | None
        rssi = self.rssi

        snr: float | None
        snr = self.snr

        application_id: None | str
        application_id = self.application_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "name": name,
                "lastSeen": last_seen,
                "offlineAfterMinutes": offline_after_minutes,
                "reportIntervalSeconds": report_interval_seconds,
                "intervalBasis": interval_basis,
                "online": online,
                "rssi": rssi,
                "snr": snr,
                "applicationId": application_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        last_seen = datetime.datetime.fromisoformat(d.pop("lastSeen"))

        offline_after_minutes = d.pop("offlineAfterMinutes")

        def _parse_report_interval_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        report_interval_seconds = _parse_report_interval_seconds(
            d.pop("reportIntervalSeconds")
        )

        interval_basis = check_interval_basis(d.pop("intervalBasis"))

        online = d.pop("online")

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

        def _parse_application_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        application_id = _parse_application_id(d.pop("applicationId"))

        device_health = cls(
            dev_eui=dev_eui,
            name=name,
            last_seen=last_seen,
            offline_after_minutes=offline_after_minutes,
            report_interval_seconds=report_interval_seconds,
            interval_basis=interval_basis,
            online=online,
            rssi=rssi,
            snr=snr,
            application_id=application_id,
        )

        device_health.additional_properties = d
        return device_health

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
