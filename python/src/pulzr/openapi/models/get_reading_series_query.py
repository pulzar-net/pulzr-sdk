from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_reading_series_query_aggregate import (
    GetReadingSeriesQueryAggregate,
    check_get_reading_series_query_aggregate,
)
from ..models.get_reading_series_query_from import (
    GetReadingSeriesQueryFrom,
    check_get_reading_series_query_from,
)
from ..models.get_reading_series_query_group_by import (
    GetReadingSeriesQueryGroupBy,
    check_get_reading_series_query_group_by,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetReadingSeriesQuery")


@_attrs_define
class GetReadingSeriesQuery:
    """
    Attributes:
        quantity (str):
        channel (str | Unset):
        from_ (GetReadingSeriesQueryFrom | Unset): The window, ending now. `since` is accepted as an alias. Default:
            'now-24h'.
        interval (str | Unset): Bucket width, `<n><s|m|h|d>`, n at least 1. Default from the window (5m up to 6 h, 1h up
            to 2 days, 6h up to 30 days, else 1d). Answered as a Postgres interval (`1 hour`).
        aggregate (GetReadingSeriesQueryAggregate | Unset):  Default: 'mean'.
        group_by (GetReadingSeriesQueryGroupBy | Unset):  Default: 'none'.
        devices (str | Unset): Comma-separated DevEUIs.
        application_id (UUID | Unset):
    """

    quantity: str
    channel: str | Unset = UNSET
    from_: GetReadingSeriesQueryFrom | Unset = "now-24h"
    interval: str | Unset = UNSET
    aggregate: GetReadingSeriesQueryAggregate | Unset = "mean"
    group_by: GetReadingSeriesQueryGroupBy | Unset = "none"
    devices: str | Unset = UNSET
    application_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quantity = self.quantity

        channel = self.channel

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_

        interval = self.interval

        aggregate: str | Unset = UNSET
        if not isinstance(self.aggregate, Unset):
            aggregate = self.aggregate

        group_by: str | Unset = UNSET
        if not isinstance(self.group_by, Unset):
            group_by = self.group_by

        devices = self.devices

        application_id: str | Unset = UNSET
        if not isinstance(self.application_id, Unset):
            application_id = str(self.application_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "quantity": quantity,
            }
        )
        if channel is not UNSET:
            field_dict["channel"] = channel
        if from_ is not UNSET:
            field_dict["from"] = from_
        if interval is not UNSET:
            field_dict["interval"] = interval
        if aggregate is not UNSET:
            field_dict["aggregate"] = aggregate
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if devices is not UNSET:
            field_dict["devices"] = devices
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quantity = d.pop("quantity")

        channel = d.pop("channel", UNSET)

        _from_ = d.pop("from", UNSET)
        from_: GetReadingSeriesQueryFrom | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = check_get_reading_series_query_from(_from_)

        interval = d.pop("interval", UNSET)

        _aggregate = d.pop("aggregate", UNSET)
        aggregate: GetReadingSeriesQueryAggregate | Unset
        if isinstance(_aggregate, Unset):
            aggregate = UNSET
        else:
            aggregate = check_get_reading_series_query_aggregate(_aggregate)

        _group_by = d.pop("groupBy", UNSET)
        group_by: GetReadingSeriesQueryGroupBy | Unset
        if isinstance(_group_by, Unset):
            group_by = UNSET
        else:
            group_by = check_get_reading_series_query_group_by(_group_by)

        devices = d.pop("devices", UNSET)

        _application_id = d.pop("applicationId", UNSET)
        application_id: UUID | Unset
        if isinstance(_application_id, Unset):
            application_id = UNSET
        else:
            application_id = UUID(_application_id)

        get_reading_series_query = cls(
            quantity=quantity,
            channel=channel,
            from_=from_,
            interval=interval,
            aggregate=aggregate,
            group_by=group_by,
            devices=devices,
            application_id=application_id,
        )

        get_reading_series_query.additional_properties = d
        return get_reading_series_query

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
