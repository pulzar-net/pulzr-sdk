from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MapperSessionRecentItem")


@_attrs_define
class MapperSessionRecentItem:
    """
    Attributes:
        time (datetime.datetime | Unset):
        gateway_id (str | Unset):
        rssi (int | Unset):
        snr (float | None | Unset):
        latitude (float | Unset):
        longitude (float | Unset):
        grade (str | Unset):
    """

    time: datetime.datetime | Unset = UNSET
    gateway_id: str | Unset = UNSET
    rssi: int | Unset = UNSET
    snr: float | None | Unset = UNSET
    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    grade: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time: str | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = self.time.isoformat()

        gateway_id = self.gateway_id

        rssi = self.rssi

        snr: float | None | Unset
        if isinstance(self.snr, Unset):
            snr = UNSET
        else:
            snr = self.snr

        latitude = self.latitude

        longitude = self.longitude

        grade = self.grade

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if time is not UNSET:
            field_dict["time"] = time
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if rssi is not UNSET:
            field_dict["rssi"] = rssi
        if snr is not UNSET:
            field_dict["snr"] = snr
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if grade is not UNSET:
            field_dict["grade"] = grade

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

        gateway_id = d.pop("gatewayId", UNSET)

        rssi = d.pop("rssi", UNSET)

        def _parse_snr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        snr = _parse_snr(d.pop("snr", UNSET))

        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        grade = d.pop("grade", UNSET)

        mapper_session_recent_item = cls(
            time=time,
            gateway_id=gateway_id,
            rssi=rssi,
            snr=snr,
            latitude=latitude,
            longitude=longitude,
            grade=grade,
        )

        mapper_session_recent_item.additional_properties = d
        return mapper_session_recent_item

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
