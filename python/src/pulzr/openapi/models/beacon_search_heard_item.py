from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BeaconSearchHeardItem")


@_attrs_define
class BeaconSearchHeardItem:
    """
    Attributes:
        gateway_id (str | Unset):
        adv_type (int | None | Unset): The frame type the gateway reported, in its package's numbering.
        frames (int | Unset):
        rssi_min (int | None | Unset):
        rssi_max (int | None | Unset):
        first (datetime.datetime | Unset):
        last (datetime.datetime | Unset):
    """

    gateway_id: str | Unset = UNSET
    adv_type: int | None | Unset = UNSET
    frames: int | Unset = UNSET
    rssi_min: int | None | Unset = UNSET
    rssi_max: int | None | Unset = UNSET
    first: datetime.datetime | Unset = UNSET
    last: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        adv_type: int | None | Unset
        if isinstance(self.adv_type, Unset):
            adv_type = UNSET
        else:
            adv_type = self.adv_type

        frames = self.frames

        rssi_min: int | None | Unset
        if isinstance(self.rssi_min, Unset):
            rssi_min = UNSET
        else:
            rssi_min = self.rssi_min

        rssi_max: int | None | Unset
        if isinstance(self.rssi_max, Unset):
            rssi_max = UNSET
        else:
            rssi_max = self.rssi_max

        first: str | Unset = UNSET
        if not isinstance(self.first, Unset):
            first = self.first.isoformat()

        last: str | Unset = UNSET
        if not isinstance(self.last, Unset):
            last = self.last.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if adv_type is not UNSET:
            field_dict["advType"] = adv_type
        if frames is not UNSET:
            field_dict["frames"] = frames
        if rssi_min is not UNSET:
            field_dict["rssiMin"] = rssi_min
        if rssi_max is not UNSET:
            field_dict["rssiMax"] = rssi_max
        if first is not UNSET:
            field_dict["first"] = first
        if last is not UNSET:
            field_dict["last"] = last

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        def _parse_adv_type(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        adv_type = _parse_adv_type(d.pop("advType", UNSET))

        frames = d.pop("frames", UNSET)

        def _parse_rssi_min(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rssi_min = _parse_rssi_min(d.pop("rssiMin", UNSET))

        def _parse_rssi_max(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rssi_max = _parse_rssi_max(d.pop("rssiMax", UNSET))

        _first = d.pop("first", UNSET)
        first: datetime.datetime | Unset
        if isinstance(_first, Unset):
            first = UNSET
        else:
            first = datetime.datetime.fromisoformat(_first)

        _last = d.pop("last", UNSET)
        last: datetime.datetime | Unset
        if isinstance(_last, Unset):
            last = UNSET
        else:
            last = datetime.datetime.fromisoformat(_last)

        beacon_search_heard_item = cls(
            gateway_id=gateway_id,
            adv_type=adv_type,
            frames=frames,
            rssi_min=rssi_min,
            rssi_max=rssi_max,
            first=first,
            last=last,
        )

        beacon_search_heard_item.additional_properties = d
        return beacon_search_heard_item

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
