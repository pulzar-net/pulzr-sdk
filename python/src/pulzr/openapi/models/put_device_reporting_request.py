from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PutDeviceReportingRequest")


@_attrs_define
class PutDeviceReportingRequest:
    """
    Attributes:
        report_interval_seconds (int | None | Unset):
        missed_reports (int | None | Unset):
        offline_at_least_minutes (int | None | Unset):
        offline_after_minutes (int | None | Unset):
    """

    report_interval_seconds: int | None | Unset = UNSET
    missed_reports: int | None | Unset = UNSET
    offline_at_least_minutes: int | None | Unset = UNSET
    offline_after_minutes: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        report_interval_seconds: int | None | Unset
        if isinstance(self.report_interval_seconds, Unset):
            report_interval_seconds = UNSET
        else:
            report_interval_seconds = self.report_interval_seconds

        missed_reports: int | None | Unset
        if isinstance(self.missed_reports, Unset):
            missed_reports = UNSET
        else:
            missed_reports = self.missed_reports

        offline_at_least_minutes: int | None | Unset
        if isinstance(self.offline_at_least_minutes, Unset):
            offline_at_least_minutes = UNSET
        else:
            offline_at_least_minutes = self.offline_at_least_minutes

        offline_after_minutes: int | None | Unset
        if isinstance(self.offline_after_minutes, Unset):
            offline_after_minutes = UNSET
        else:
            offline_after_minutes = self.offline_after_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if report_interval_seconds is not UNSET:
            field_dict["reportIntervalSeconds"] = report_interval_seconds
        if missed_reports is not UNSET:
            field_dict["missedReports"] = missed_reports
        if offline_at_least_minutes is not UNSET:
            field_dict["offlineAtLeastMinutes"] = offline_at_least_minutes
        if offline_after_minutes is not UNSET:
            field_dict["offlineAfterMinutes"] = offline_after_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_report_interval_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        report_interval_seconds = _parse_report_interval_seconds(
            d.pop("reportIntervalSeconds", UNSET)
        )

        def _parse_missed_reports(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        missed_reports = _parse_missed_reports(d.pop("missedReports", UNSET))

        def _parse_offline_at_least_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        offline_at_least_minutes = _parse_offline_at_least_minutes(
            d.pop("offlineAtLeastMinutes", UNSET)
        )

        def _parse_offline_after_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        offline_after_minutes = _parse_offline_after_minutes(
            d.pop("offlineAfterMinutes", UNSET)
        )

        put_device_reporting_request = cls(
            report_interval_seconds=report_interval_seconds,
            missed_reports=missed_reports,
            offline_at_least_minutes=offline_at_least_minutes,
            offline_after_minutes=offline_after_minutes,
        )

        put_device_reporting_request.additional_properties = d
        return put_device_reporting_request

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
