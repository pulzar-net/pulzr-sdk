from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="KpisDevices")


@_attrs_define
class KpisDevices:
    """
    Attributes:
        applications (int | Unset):
        registered (int | Unset): LoRaWAN devices registered in the LNS.
        uplinks_last_hour (int | Unset):
        uplinks_last_day (int | Unset):
        devices_reporting (int | Unset): Heard in the last 6 hours.
        devices_seen_ever (int | Unset): Heard in the last 30 days.
        mean_rssi (int | None | Unset):
        mean_snr (float | None | Unset):
        quiet (int | Unset):
        limit (int | None | Unset):
    """

    applications: int | Unset = UNSET
    registered: int | Unset = UNSET
    uplinks_last_hour: int | Unset = UNSET
    uplinks_last_day: int | Unset = UNSET
    devices_reporting: int | Unset = UNSET
    devices_seen_ever: int | Unset = UNSET
    mean_rssi: int | None | Unset = UNSET
    mean_snr: float | None | Unset = UNSET
    quiet: int | Unset = UNSET
    limit: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        applications = self.applications

        registered = self.registered

        uplinks_last_hour = self.uplinks_last_hour

        uplinks_last_day = self.uplinks_last_day

        devices_reporting = self.devices_reporting

        devices_seen_ever = self.devices_seen_ever

        mean_rssi: int | None | Unset
        if isinstance(self.mean_rssi, Unset):
            mean_rssi = UNSET
        else:
            mean_rssi = self.mean_rssi

        mean_snr: float | None | Unset
        if isinstance(self.mean_snr, Unset):
            mean_snr = UNSET
        else:
            mean_snr = self.mean_snr

        quiet = self.quiet

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if applications is not UNSET:
            field_dict["applications"] = applications
        if registered is not UNSET:
            field_dict["registered"] = registered
        if uplinks_last_hour is not UNSET:
            field_dict["uplinksLastHour"] = uplinks_last_hour
        if uplinks_last_day is not UNSET:
            field_dict["uplinksLastDay"] = uplinks_last_day
        if devices_reporting is not UNSET:
            field_dict["devicesReporting"] = devices_reporting
        if devices_seen_ever is not UNSET:
            field_dict["devicesSeenEver"] = devices_seen_ever
        if mean_rssi is not UNSET:
            field_dict["meanRssi"] = mean_rssi
        if mean_snr is not UNSET:
            field_dict["meanSnr"] = mean_snr
        if quiet is not UNSET:
            field_dict["quiet"] = quiet
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        applications = d.pop("applications", UNSET)

        registered = d.pop("registered", UNSET)

        uplinks_last_hour = d.pop("uplinksLastHour", UNSET)

        uplinks_last_day = d.pop("uplinksLastDay", UNSET)

        devices_reporting = d.pop("devicesReporting", UNSET)

        devices_seen_ever = d.pop("devicesSeenEver", UNSET)

        def _parse_mean_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mean_rssi = _parse_mean_rssi(d.pop("meanRssi", UNSET))

        def _parse_mean_snr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mean_snr = _parse_mean_snr(d.pop("meanSnr", UNSET))

        quiet = d.pop("quiet", UNSET)

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        kpis_devices = cls(
            applications=applications,
            registered=registered,
            uplinks_last_hour=uplinks_last_hour,
            uplinks_last_day=uplinks_last_day,
            devices_reporting=devices_reporting,
            devices_seen_ever=devices_seen_ever,
            mean_rssi=mean_rssi,
            mean_snr=mean_snr,
            quiet=quiet,
            limit=limit,
        )

        kpis_devices.additional_properties = d
        return kpis_devices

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
