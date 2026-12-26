from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.panel_series_change import PanelSeriesChange
    from ..models.panel_series_latest import PanelSeriesLatest
    from ..models.panel_series_sery import PanelSeriesSery


T = TypeVar("T", bound="PanelSeries")


@_attrs_define
class PanelSeries:
    """
    Attributes:
        series (list[PanelSeriesSery]):
        keys (list[str]):
        from_ (datetime.datetime):
        to (datetime.datetime):
        interval (str): As a Postgres interval, e.g. `1 hour`.
        band (bool | Unset): The points carry `__lo` and `__hi`.
        changes (list[PanelSeriesChange] | Unset):
        latest (PanelSeriesLatest | Unset):
    """

    series: list[PanelSeriesSery]
    keys: list[str]
    from_: datetime.datetime
    to: datetime.datetime
    interval: str
    band: bool | Unset = UNSET
    changes: list[PanelSeriesChange] | Unset = UNSET
    latest: PanelSeriesLatest | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        keys = self.keys

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        interval = self.interval

        band = self.band

        changes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.changes, Unset):
            changes = []
            for changes_item_data in self.changes:
                changes_item = changes_item_data.to_dict()
                changes.append(changes_item)

        latest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest, Unset):
            latest = self.latest.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "series": series,
                "keys": keys,
                "from": from_,
                "to": to,
                "interval": interval,
            }
        )
        if band is not UNSET:
            field_dict["band"] = band
        if changes is not UNSET:
            field_dict["changes"] = changes
        if latest is not UNSET:
            field_dict["latest"] = latest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.panel_series_change import PanelSeriesChange  # noqa: PLC0415
        from ..models.panel_series_latest import PanelSeriesLatest  # noqa: PLC0415
        from ..models.panel_series_sery import PanelSeriesSery  # noqa: PLC0415

        d = dict(src_dict)
        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = PanelSeriesSery.from_dict(series_item_data)

            series.append(series_item)

        keys = cast(list[str], d.pop("keys"))

        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        to = datetime.datetime.fromisoformat(d.pop("to"))

        interval = d.pop("interval")

        band = d.pop("band", UNSET)

        _changes = d.pop("changes", UNSET)
        changes: list[PanelSeriesChange] | Unset = UNSET
        if _changes is not UNSET:
            changes = []
            for changes_item_data in _changes:
                changes_item = PanelSeriesChange.from_dict(changes_item_data)

                changes.append(changes_item)

        _latest = d.pop("latest", UNSET)
        latest: PanelSeriesLatest | Unset
        if isinstance(_latest, Unset):
            latest = UNSET
        else:
            latest = PanelSeriesLatest.from_dict(_latest)

        panel_series = cls(
            series=series,
            keys=keys,
            from_=from_,
            to=to,
            interval=interval,
            band=band,
            changes=changes,
            latest=latest,
        )

        panel_series.additional_properties = d
        return panel_series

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
