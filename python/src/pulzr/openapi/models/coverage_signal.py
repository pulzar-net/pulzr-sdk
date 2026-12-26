from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CoverageSignal")


@_attrs_define
class CoverageSignal:
    """
    Attributes:
        gateway_id (str | Unset):
        samples (int | Unset):
        rssi (float | Unset):
        rssi_max (int | Unset):
        snr (float | None | Unset):
        snr_max (float | None | Unset):
        first_at (datetime.datetime | Unset):
        last_at (datetime.datetime | Unset):
    """

    gateway_id: str | Unset = UNSET
    samples: int | Unset = UNSET
    rssi: float | Unset = UNSET
    rssi_max: int | Unset = UNSET
    snr: float | None | Unset = UNSET
    snr_max: float | None | Unset = UNSET
    first_at: datetime.datetime | Unset = UNSET
    last_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        samples = self.samples

        rssi = self.rssi

        rssi_max = self.rssi_max

        snr: float | None | Unset
        if isinstance(self.snr, Unset):
            snr = UNSET
        else:
            snr = self.snr

        snr_max: float | None | Unset
        if isinstance(self.snr_max, Unset):
            snr_max = UNSET
        else:
            snr_max = self.snr_max

        first_at: str | Unset = UNSET
        if not isinstance(self.first_at, Unset):
            first_at = self.first_at.isoformat()

        last_at: str | Unset = UNSET
        if not isinstance(self.last_at, Unset):
            last_at = self.last_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if samples is not UNSET:
            field_dict["samples"] = samples
        if rssi is not UNSET:
            field_dict["rssi"] = rssi
        if rssi_max is not UNSET:
            field_dict["rssiMax"] = rssi_max
        if snr is not UNSET:
            field_dict["snr"] = snr
        if snr_max is not UNSET:
            field_dict["snrMax"] = snr_max
        if first_at is not UNSET:
            field_dict["firstAt"] = first_at
        if last_at is not UNSET:
            field_dict["lastAt"] = last_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        samples = d.pop("samples", UNSET)

        rssi = d.pop("rssi", UNSET)

        rssi_max = d.pop("rssiMax", UNSET)

        def _parse_snr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        snr = _parse_snr(d.pop("snr", UNSET))

        def _parse_snr_max(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        snr_max = _parse_snr_max(d.pop("snrMax", UNSET))

        _first_at = d.pop("firstAt", UNSET)
        first_at: datetime.datetime | Unset
        if isinstance(_first_at, Unset):
            first_at = UNSET
        else:
            first_at = datetime.datetime.fromisoformat(_first_at)

        _last_at = d.pop("lastAt", UNSET)
        last_at: datetime.datetime | Unset
        if isinstance(_last_at, Unset):
            last_at = UNSET
        else:
            last_at = datetime.datetime.fromisoformat(_last_at)

        coverage_signal = cls(
            gateway_id=gateway_id,
            samples=samples,
            rssi=rssi,
            rssi_max=rssi_max,
            snr=snr,
            snr_max=snr_max,
            first_at=first_at,
            last_at=last_at,
        )

        coverage_signal.additional_properties = d
        return coverage_signal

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
