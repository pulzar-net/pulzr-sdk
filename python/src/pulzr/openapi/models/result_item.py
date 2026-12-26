from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.result_item_exceeded_item import (
    ResultItemExceededItem,
    check_result_item_exceeded_item,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.result_item_spreading_factors import ResultItemSpreadingFactors


T = TypeVar("T", bound="ResultItem")


@_attrs_define
class ResultItem:
    """
    Attributes:
        day (datetime.date | Unset):
        uplinks (int | Unset):
        uplink_airtime_ms (float | Unset):
        uplinks_unmeasured (int | Unset):
        downlinks (int | Unset):
        downlink_airtime_ms (float | Unset): A floor; each downlink is priced as the empty frame.
        spreading_factors (ResultItemSpreadingFactors | Unset): Uplinks per spreading factor, keyed "7" to "12".
        exceeded (list[ResultItemExceededItem] | Unset):
        warned_at (datetime.datetime | None | Unset): When device.fair_use_exceeded was sent for this day.
        dev_eui (str | Unset):
        name (None | str | Unset):
        share (float | None | Unset): The larger of the device's two shares of its allowance; 1 is at the limit.
    """

    day: datetime.date | Unset = UNSET
    uplinks: int | Unset = UNSET
    uplink_airtime_ms: float | Unset = UNSET
    uplinks_unmeasured: int | Unset = UNSET
    downlinks: int | Unset = UNSET
    downlink_airtime_ms: float | Unset = UNSET
    spreading_factors: ResultItemSpreadingFactors | Unset = UNSET
    exceeded: list[ResultItemExceededItem] | Unset = UNSET
    warned_at: datetime.datetime | None | Unset = UNSET
    dev_eui: str | Unset = UNSET
    name: None | str | Unset = UNSET
    share: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        day: str | Unset = UNSET
        if not isinstance(self.day, Unset):
            day = self.day.isoformat()

        uplinks = self.uplinks

        uplink_airtime_ms = self.uplink_airtime_ms

        uplinks_unmeasured = self.uplinks_unmeasured

        downlinks = self.downlinks

        downlink_airtime_ms = self.downlink_airtime_ms

        spreading_factors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spreading_factors, Unset):
            spreading_factors = self.spreading_factors.to_dict()

        exceeded: list[str] | Unset = UNSET
        if not isinstance(self.exceeded, Unset):
            exceeded = []
            for exceeded_item_data in self.exceeded:
                exceeded_item: str = exceeded_item_data
                exceeded.append(exceeded_item)

        warned_at: None | str | Unset
        if isinstance(self.warned_at, Unset):
            warned_at = UNSET
        elif isinstance(self.warned_at, datetime.datetime):
            warned_at = self.warned_at.isoformat()
        else:
            warned_at = self.warned_at

        dev_eui = self.dev_eui

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        share: float | None | Unset
        if isinstance(self.share, Unset):
            share = UNSET
        else:
            share = self.share

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if day is not UNSET:
            field_dict["day"] = day
        if uplinks is not UNSET:
            field_dict["uplinks"] = uplinks
        if uplink_airtime_ms is not UNSET:
            field_dict["uplinkAirtimeMs"] = uplink_airtime_ms
        if uplinks_unmeasured is not UNSET:
            field_dict["uplinksUnmeasured"] = uplinks_unmeasured
        if downlinks is not UNSET:
            field_dict["downlinks"] = downlinks
        if downlink_airtime_ms is not UNSET:
            field_dict["downlinkAirtimeMs"] = downlink_airtime_ms
        if spreading_factors is not UNSET:
            field_dict["spreadingFactors"] = spreading_factors
        if exceeded is not UNSET:
            field_dict["exceeded"] = exceeded
        if warned_at is not UNSET:
            field_dict["warnedAt"] = warned_at
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if name is not UNSET:
            field_dict["name"] = name
        if share is not UNSET:
            field_dict["share"] = share

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_item_spreading_factors import ResultItemSpreadingFactors  # noqa: PLC0415

        d = dict(src_dict)
        _day = d.pop("day", UNSET)
        day: datetime.date | Unset
        if isinstance(_day, Unset):
            day = UNSET
        else:
            day = datetime.date.fromisoformat(_day)

        uplinks = d.pop("uplinks", UNSET)

        uplink_airtime_ms = d.pop("uplinkAirtimeMs", UNSET)

        uplinks_unmeasured = d.pop("uplinksUnmeasured", UNSET)

        downlinks = d.pop("downlinks", UNSET)

        downlink_airtime_ms = d.pop("downlinkAirtimeMs", UNSET)

        _spreading_factors = d.pop("spreadingFactors", UNSET)
        spreading_factors: ResultItemSpreadingFactors | Unset
        if isinstance(_spreading_factors, Unset):
            spreading_factors = UNSET
        else:
            spreading_factors = ResultItemSpreadingFactors.from_dict(_spreading_factors)

        _exceeded = d.pop("exceeded", UNSET)
        exceeded: list[ResultItemExceededItem] | Unset = UNSET
        if _exceeded is not UNSET:
            exceeded = []
            for exceeded_item_data in _exceeded:
                exceeded_item = check_result_item_exceeded_item(exceeded_item_data)

                exceeded.append(exceeded_item)

        def _parse_warned_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                warned_at_type_0 = datetime.datetime.fromisoformat(data)

                return warned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        warned_at = _parse_warned_at(d.pop("warnedAt", UNSET))

        dev_eui = d.pop("devEui", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_share(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        share = _parse_share(d.pop("share", UNSET))

        result_item = cls(
            day=day,
            uplinks=uplinks,
            uplink_airtime_ms=uplink_airtime_ms,
            uplinks_unmeasured=uplinks_unmeasured,
            downlinks=downlinks,
            downlink_airtime_ms=downlink_airtime_ms,
            spreading_factors=spreading_factors,
            exceeded=exceeded,
            warned_at=warned_at,
            dev_eui=dev_eui,
            name=name,
            share=share,
        )

        result_item.additional_properties = d
        return result_item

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
