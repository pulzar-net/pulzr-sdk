from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.analytics_request_metric import (
    AnalyticsRequestMetric,
    check_analytics_request_metric,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.time_range import TimeRange


T = TypeVar("T", bound="AnalyticsRequest")


@_attrs_define
class AnalyticsRequest:
    """
    Attributes:
        metric (AnalyticsRequestMetric):
        field (str):
        equals (float | Unset): The value that means "in the state". Without it, true or non-zero.
        devices (list[str] | Unset):
        application_id (UUID | Unset):
        time_range (TimeRange | Unset): `now`, `now-<n><s|m|h|d>` or ISO-8601. Default the last 24 h. Trimmed to the
            org's retention.
        interval (str | Unset):
        lookback (str | Unset): Read this far back from the range's end, instead of from its start.
        timezone (str | Unset): IANA zone hours and weekdays are counted in. UTC by default.
        hold_for (str | Unset): How long a reading holds before silence ends a stay. 2 hours by default.
    """

    metric: AnalyticsRequestMetric
    field: str
    equals: float | Unset = UNSET
    devices: list[str] | Unset = UNSET
    application_id: UUID | Unset = UNSET
    time_range: TimeRange | Unset = UNSET
    interval: str | Unset = UNSET
    lookback: str | Unset = UNSET
    timezone: str | Unset = UNSET
    hold_for: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        metric: str = self.metric

        field = self.field

        equals = self.equals

        devices: list[str] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = self.devices

        application_id: str | Unset = UNSET
        if not isinstance(self.application_id, Unset):
            application_id = str(self.application_id)

        time_range: dict[str, Any] | Unset = UNSET
        if not isinstance(self.time_range, Unset):
            time_range = self.time_range.to_dict()

        interval = self.interval

        lookback = self.lookback

        timezone = self.timezone

        hold_for = self.hold_for

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metric": metric,
                "field": field,
            }
        )
        if equals is not UNSET:
            field_dict["equals"] = equals
        if devices is not UNSET:
            field_dict["devices"] = devices
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if time_range is not UNSET:
            field_dict["timeRange"] = time_range
        if interval is not UNSET:
            field_dict["interval"] = interval
        if lookback is not UNSET:
            field_dict["lookback"] = lookback
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if hold_for is not UNSET:
            field_dict["holdFor"] = hold_for

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.time_range import TimeRange  # noqa: PLC0415

        d = dict(src_dict)
        metric = check_analytics_request_metric(d.pop("metric"))

        field = d.pop("field")

        equals = d.pop("equals", UNSET)

        devices = cast(list[str], d.pop("devices", UNSET))

        _application_id = d.pop("applicationId", UNSET)
        application_id: UUID | Unset
        if isinstance(_application_id, Unset):
            application_id = UNSET
        else:
            application_id = UUID(_application_id)

        _time_range = d.pop("timeRange", UNSET)
        time_range: TimeRange | Unset
        if isinstance(_time_range, Unset):
            time_range = UNSET
        else:
            time_range = TimeRange.from_dict(_time_range)

        interval = d.pop("interval", UNSET)

        lookback = d.pop("lookback", UNSET)

        timezone = d.pop("timezone", UNSET)

        hold_for = d.pop("holdFor", UNSET)

        analytics_request = cls(
            metric=metric,
            field=field,
            equals=equals,
            devices=devices,
            application_id=application_id,
            time_range=time_range,
            interval=interval,
            lookback=lookback,
            timezone=timezone,
            hold_for=hold_for,
        )

        analytics_request.additional_properties = d
        return analytics_request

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
