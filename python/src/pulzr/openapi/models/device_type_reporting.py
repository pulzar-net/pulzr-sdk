from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_type_reporting_defaults import DeviceTypeReportingDefaults


T = TypeVar("T", bound="DeviceTypeReporting")


@_attrs_define
class DeviceTypeReporting:
    """
    Attributes:
        device_type_id (UUID):
        missed_reports (int | None):
        offline_at_least_minutes (int | None):
        offline_after_minutes (int | None):
        defaults (DeviceTypeReportingDefaults): What each comes to when unset.
    """

    device_type_id: UUID
    missed_reports: int | None
    offline_at_least_minutes: int | None
    offline_after_minutes: int | None
    defaults: DeviceTypeReportingDefaults
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_type_id = str(self.device_type_id)

        missed_reports: int | None
        missed_reports = self.missed_reports

        offline_at_least_minutes: int | None
        offline_at_least_minutes = self.offline_at_least_minutes

        offline_after_minutes: int | None
        offline_after_minutes = self.offline_after_minutes

        defaults = self.defaults.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deviceTypeId": device_type_id,
                "missedReports": missed_reports,
                "offlineAtLeastMinutes": offline_at_least_minutes,
                "offlineAfterMinutes": offline_after_minutes,
                "defaults": defaults,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_type_reporting_defaults import DeviceTypeReportingDefaults  # noqa: PLC0415

        d = dict(src_dict)
        device_type_id = UUID(d.pop("deviceTypeId"))

        def _parse_missed_reports(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        missed_reports = _parse_missed_reports(d.pop("missedReports"))

        def _parse_offline_at_least_minutes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        offline_at_least_minutes = _parse_offline_at_least_minutes(
            d.pop("offlineAtLeastMinutes")
        )

        def _parse_offline_after_minutes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        offline_after_minutes = _parse_offline_after_minutes(
            d.pop("offlineAfterMinutes")
        )

        defaults = DeviceTypeReportingDefaults.from_dict(d.pop("defaults"))

        device_type_reporting = cls(
            device_type_id=device_type_id,
            missed_reports=missed_reports,
            offline_at_least_minutes=offline_at_least_minutes,
            offline_after_minutes=offline_after_minutes,
            defaults=defaults,
        )

        device_type_reporting.additional_properties = d
        return device_type_reporting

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
