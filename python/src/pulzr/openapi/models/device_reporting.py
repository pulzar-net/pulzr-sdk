from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.interval_basis import IntervalBasis, check_interval_basis
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.offline_settings import OfflineSettings


T = TypeVar("T", bound="DeviceReporting")


@_attrs_define
class DeviceReporting:
    """
    Attributes:
        offline_after_minutes (int): Silence longer than this is offline.
        interval_seconds (int | None): The interval the threshold is computed from.
        basis (IntervalBasis): Where the threshold came from: an interval set on the device, one
            estimated from two weeks of uplinks, or, with neither, the
            `offlineAfterMinutes` set on the device, its type's in this org, or
            the deployment default.
        estimated_seconds (int | None): From two weeks of uplinks, its own and its peers' on the same device profile;
            null below six gaps.
        set_seconds (int | None):
        missed_reports (int):
        at_least_minutes (int | None | Unset): The least silence that makes it offline, or null.
        device_type_id (None | str | Unset): The type whose defaults it takes.
        own (OfflineSettings | Unset): When a device counts as offline. Each null takes the next one down (a device's,
            then its type's in the org, then the deployment's).
        type_default (OfflineSettings | Unset): When a device counts as offline. Each null takes the next one down (a
            device's, then its type's in the org, then the deployment's).
    """

    offline_after_minutes: int
    interval_seconds: int | None
    basis: IntervalBasis
    estimated_seconds: int | None
    set_seconds: int | None
    missed_reports: int
    at_least_minutes: int | None | Unset = UNSET
    device_type_id: None | str | Unset = UNSET
    own: OfflineSettings | Unset = UNSET
    type_default: OfflineSettings | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offline_after_minutes = self.offline_after_minutes

        interval_seconds: int | None
        interval_seconds = self.interval_seconds

        basis: str = self.basis

        estimated_seconds: int | None
        estimated_seconds = self.estimated_seconds

        set_seconds: int | None
        set_seconds = self.set_seconds

        missed_reports = self.missed_reports

        at_least_minutes: int | None | Unset
        if isinstance(self.at_least_minutes, Unset):
            at_least_minutes = UNSET
        else:
            at_least_minutes = self.at_least_minutes

        device_type_id: None | str | Unset
        if isinstance(self.device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = self.device_type_id

        own: dict[str, Any] | Unset = UNSET
        if not isinstance(self.own, Unset):
            own = self.own.to_dict()

        type_default: dict[str, Any] | Unset = UNSET
        if not isinstance(self.type_default, Unset):
            type_default = self.type_default.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offlineAfterMinutes": offline_after_minutes,
                "intervalSeconds": interval_seconds,
                "basis": basis,
                "estimatedSeconds": estimated_seconds,
                "setSeconds": set_seconds,
                "missedReports": missed_reports,
            }
        )
        if at_least_minutes is not UNSET:
            field_dict["atLeastMinutes"] = at_least_minutes
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if own is not UNSET:
            field_dict["own"] = own
        if type_default is not UNSET:
            field_dict["typeDefault"] = type_default

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.offline_settings import OfflineSettings  # noqa: PLC0415

        d = dict(src_dict)
        offline_after_minutes = d.pop("offlineAfterMinutes")

        def _parse_interval_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        interval_seconds = _parse_interval_seconds(d.pop("intervalSeconds"))

        basis = check_interval_basis(d.pop("basis"))

        def _parse_estimated_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        estimated_seconds = _parse_estimated_seconds(d.pop("estimatedSeconds"))

        def _parse_set_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        set_seconds = _parse_set_seconds(d.pop("setSeconds"))

        missed_reports = d.pop("missedReports")

        def _parse_at_least_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        at_least_minutes = _parse_at_least_minutes(d.pop("atLeastMinutes", UNSET))

        def _parse_device_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId", UNSET))

        _own = d.pop("own", UNSET)
        own: OfflineSettings | Unset
        if isinstance(_own, Unset):
            own = UNSET
        else:
            own = OfflineSettings.from_dict(_own)

        _type_default = d.pop("typeDefault", UNSET)
        type_default: OfflineSettings | Unset
        if isinstance(_type_default, Unset):
            type_default = UNSET
        else:
            type_default = OfflineSettings.from_dict(_type_default)

        device_reporting = cls(
            offline_after_minutes=offline_after_minutes,
            interval_seconds=interval_seconds,
            basis=basis,
            estimated_seconds=estimated_seconds,
            set_seconds=set_seconds,
            missed_reports=missed_reports,
            at_least_minutes=at_least_minutes,
            device_type_id=device_type_id,
            own=own,
            type_default=type_default,
        )

        device_reporting.additional_properties = d
        return device_reporting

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
