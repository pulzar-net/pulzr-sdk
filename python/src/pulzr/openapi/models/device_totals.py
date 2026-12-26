from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceTotals")


@_attrs_define
class DeviceTotals:
    """
    Attributes:
        uplinks (int | Unset):
        first_seen (datetime.datetime | None | Unset):
        last_seen (datetime.datetime | None | Unset):
        avg_rssi (float | None | Unset):
        avg_snr (float | None | Unset):
        per_hour (float | None | Unset): Uplinks per hour over the last 24 h; null when none arrived.
    """

    uplinks: int | Unset = UNSET
    first_seen: datetime.datetime | None | Unset = UNSET
    last_seen: datetime.datetime | None | Unset = UNSET
    avg_rssi: float | None | Unset = UNSET
    avg_snr: float | None | Unset = UNSET
    per_hour: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uplinks = self.uplinks

        first_seen: None | str | Unset
        if isinstance(self.first_seen, Unset):
            first_seen = UNSET
        elif isinstance(self.first_seen, datetime.datetime):
            first_seen = self.first_seen.isoformat()
        else:
            first_seen = self.first_seen

        last_seen: None | str | Unset
        if isinstance(self.last_seen, Unset):
            last_seen = UNSET
        elif isinstance(self.last_seen, datetime.datetime):
            last_seen = self.last_seen.isoformat()
        else:
            last_seen = self.last_seen

        avg_rssi: float | None | Unset
        if isinstance(self.avg_rssi, Unset):
            avg_rssi = UNSET
        else:
            avg_rssi = self.avg_rssi

        avg_snr: float | None | Unset
        if isinstance(self.avg_snr, Unset):
            avg_snr = UNSET
        else:
            avg_snr = self.avg_snr

        per_hour: float | None | Unset
        if isinstance(self.per_hour, Unset):
            per_hour = UNSET
        else:
            per_hour = self.per_hour

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uplinks is not UNSET:
            field_dict["uplinks"] = uplinks
        if first_seen is not UNSET:
            field_dict["firstSeen"] = first_seen
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if avg_rssi is not UNSET:
            field_dict["avgRssi"] = avg_rssi
        if avg_snr is not UNSET:
            field_dict["avgSnr"] = avg_snr
        if per_hour is not UNSET:
            field_dict["perHour"] = per_hour

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uplinks = d.pop("uplinks", UNSET)

        def _parse_first_seen(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_seen_type_0 = datetime.datetime.fromisoformat(data)

                return first_seen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_seen = _parse_first_seen(d.pop("firstSeen", UNSET))

        def _parse_last_seen(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_seen = _parse_last_seen(d.pop("lastSeen", UNSET))

        def _parse_avg_rssi(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_rssi = _parse_avg_rssi(d.pop("avgRssi", UNSET))

        def _parse_avg_snr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_snr = _parse_avg_snr(d.pop("avgSnr", UNSET))

        def _parse_per_hour(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        per_hour = _parse_per_hour(d.pop("perHour", UNSET))

        device_totals = cls(
            uplinks=uplinks,
            first_seen=first_seen,
            last_seen=last_seen,
            avg_rssi=avg_rssi,
            avg_snr=avg_snr,
            per_hour=per_hour,
        )

        device_totals.additional_properties = d
        return device_totals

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
