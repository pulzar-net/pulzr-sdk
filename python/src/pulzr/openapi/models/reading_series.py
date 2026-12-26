from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.reading_series_group_by import (
    ReadingSeriesGroupBy,
    check_reading_series_group_by,
)
from ..models.reading_series_kind import ReadingSeriesKind, check_reading_series_kind

if TYPE_CHECKING:
    from ..models.reading_series_names import ReadingSeriesNames
    from ..models.reading_series_sery import ReadingSeriesSery


T = TypeVar("T", bound="ReadingSeries")


@_attrs_define
class ReadingSeries:
    """
    Attributes:
        quantity (str):
        channel (None | str):
        unit (str):
        kind (ReadingSeriesKind):
        aggregate (str):
        interval (str): As a Postgres interval, e.g. `1 hour`.
        group_by (ReadingSeriesGroupBy):
        from_ (datetime.datetime):
        to (datetime.datetime):
        keys (list[str]):
        names (ReadingSeriesNames): DevEUI to name, with `groupBy=device`.
        series (list[ReadingSeriesSery]):
    """

    quantity: str
    channel: None | str
    unit: str
    kind: ReadingSeriesKind
    aggregate: str
    interval: str
    group_by: ReadingSeriesGroupBy
    from_: datetime.datetime
    to: datetime.datetime
    keys: list[str]
    names: ReadingSeriesNames
    series: list[ReadingSeriesSery]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quantity = self.quantity

        channel: None | str
        channel = self.channel

        unit = self.unit

        kind: str = self.kind

        aggregate = self.aggregate

        interval = self.interval

        group_by: str = self.group_by

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        keys = self.keys

        names = self.names.to_dict()

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "quantity": quantity,
                "channel": channel,
                "unit": unit,
                "kind": kind,
                "aggregate": aggregate,
                "interval": interval,
                "groupBy": group_by,
                "from": from_,
                "to": to,
                "keys": keys,
                "names": names,
                "series": series,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reading_series_names import ReadingSeriesNames  # noqa: PLC0415
        from ..models.reading_series_sery import ReadingSeriesSery  # noqa: PLC0415

        d = dict(src_dict)
        quantity = d.pop("quantity")

        def _parse_channel(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel = _parse_channel(d.pop("channel"))

        unit = d.pop("unit")

        kind = check_reading_series_kind(d.pop("kind"))

        aggregate = d.pop("aggregate")

        interval = d.pop("interval")

        group_by = check_reading_series_group_by(d.pop("groupBy"))

        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        to = datetime.datetime.fromisoformat(d.pop("to"))

        keys = cast(list[str], d.pop("keys"))

        names = ReadingSeriesNames.from_dict(d.pop("names"))

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReadingSeriesSery.from_dict(series_item_data)

            series.append(series_item)

        reading_series = cls(
            quantity=quantity,
            channel=channel,
            unit=unit,
            kind=kind,
            aggregate=aggregate,
            interval=interval,
            group_by=group_by,
            from_=from_,
            to=to,
            keys=keys,
            names=names,
            series=series,
        )

        reading_series.additional_properties = d
        return reading_series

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
