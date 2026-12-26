from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceTypeReportingDefaults")


@_attrs_define
class DeviceTypeReportingDefaults:
    """What each comes to when unset.

    Attributes:
        missed_reports (int | Unset):
        offline_at_least_minutes (int | None | Unset):
        offline_after_minutes (int | Unset):
    """

    missed_reports: int | Unset = UNSET
    offline_at_least_minutes: int | None | Unset = UNSET
    offline_after_minutes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        missed_reports = self.missed_reports

        offline_at_least_minutes: int | None | Unset
        if isinstance(self.offline_at_least_minutes, Unset):
            offline_at_least_minutes = UNSET
        else:
            offline_at_least_minutes = self.offline_at_least_minutes

        offline_after_minutes = self.offline_after_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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
        missed_reports = d.pop("missedReports", UNSET)

        def _parse_offline_at_least_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        offline_at_least_minutes = _parse_offline_at_least_minutes(
            d.pop("offlineAtLeastMinutes", UNSET)
        )

        offline_after_minutes = d.pop("offlineAfterMinutes", UNSET)

        device_type_reporting_defaults = cls(
            missed_reports=missed_reports,
            offline_at_least_minutes=offline_at_least_minutes,
            offline_after_minutes=offline_after_minutes,
        )

        device_type_reporting_defaults.additional_properties = d
        return device_type_reporting_defaults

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
