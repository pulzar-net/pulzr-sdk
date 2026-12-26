from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.airtime_day import AirtimeDay
    from ..models.device_airtime_spreading_factors import DeviceAirtimeSpreadingFactors
    from ..models.device_airtime_total import DeviceAirtimeTotal
    from ..models.fair_use_policy import FairUsePolicy


T = TypeVar("T", bound="DeviceAirtime")


@_attrs_define
class DeviceAirtime:
    """
    Attributes:
        dev_eui (str | Unset):
        policy (FairUsePolicy | Unset): Per device per UTC day. null is no limit. There is no mode that drops traffic.
        today (AirtimeDay | Unset):
        days (list[AirtimeDay] | Unset):
        total (DeviceAirtimeTotal | Unset):
        spreading_factors (DeviceAirtimeSpreadingFactors | Unset):
    """

    dev_eui: str | Unset = UNSET
    policy: FairUsePolicy | Unset = UNSET
    today: AirtimeDay | Unset = UNSET
    days: list[AirtimeDay] | Unset = UNSET
    total: DeviceAirtimeTotal | Unset = UNSET
    spreading_factors: DeviceAirtimeSpreadingFactors | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.policy, Unset):
            policy = self.policy.to_dict()

        today: dict[str, Any] | Unset = UNSET
        if not isinstance(self.today, Unset):
            today = self.today.to_dict()

        days: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.days, Unset):
            days = []
            for days_item_data in self.days:
                days_item = days_item_data.to_dict()
                days.append(days_item)

        total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total, Unset):
            total = self.total.to_dict()

        spreading_factors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spreading_factors, Unset):
            spreading_factors = self.spreading_factors.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if policy is not UNSET:
            field_dict["policy"] = policy
        if today is not UNSET:
            field_dict["today"] = today
        if days is not UNSET:
            field_dict["days"] = days
        if total is not UNSET:
            field_dict["total"] = total
        if spreading_factors is not UNSET:
            field_dict["spreadingFactors"] = spreading_factors

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airtime_day import AirtimeDay  # noqa: PLC0415
        from ..models.device_airtime_spreading_factors import (
            DeviceAirtimeSpreadingFactors,  # noqa: PLC0415
        )
        from ..models.device_airtime_total import DeviceAirtimeTotal  # noqa: PLC0415
        from ..models.fair_use_policy import FairUsePolicy  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        _policy = d.pop("policy", UNSET)
        policy: FairUsePolicy | Unset
        if isinstance(_policy, Unset):
            policy = UNSET
        else:
            policy = FairUsePolicy.from_dict(_policy)

        _today = d.pop("today", UNSET)
        today: AirtimeDay | Unset
        if isinstance(_today, Unset):
            today = UNSET
        else:
            today = AirtimeDay.from_dict(_today)

        _days = d.pop("days", UNSET)
        days: list[AirtimeDay] | Unset = UNSET
        if _days is not UNSET:
            days = []
            for days_item_data in _days:
                days_item = AirtimeDay.from_dict(days_item_data)

                days.append(days_item)

        _total = d.pop("total", UNSET)
        total: DeviceAirtimeTotal | Unset
        if isinstance(_total, Unset):
            total = UNSET
        else:
            total = DeviceAirtimeTotal.from_dict(_total)

        _spreading_factors = d.pop("spreadingFactors", UNSET)
        spreading_factors: DeviceAirtimeSpreadingFactors | Unset
        if isinstance(_spreading_factors, Unset):
            spreading_factors = UNSET
        else:
            spreading_factors = DeviceAirtimeSpreadingFactors.from_dict(
                _spreading_factors
            )

        device_airtime = cls(
            dev_eui=dev_eui,
            policy=policy,
            today=today,
            days=days,
            total=total,
            spreading_factors=spreading_factors,
        )

        device_airtime.additional_properties = d
        return device_airtime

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
