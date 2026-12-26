from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fair_use_policy import FairUsePolicy
    from ..models.result_item import ResultItem


T = TypeVar("T", bound="OrgAirtime")


@_attrs_define
class OrgAirtime:
    """
    Attributes:
        result (list[ResultItem]):
        day (datetime.date | Unset):
        policy (FairUsePolicy | Unset): Per device per UTC day. null is no limit. There is no mode that drops traffic.
        devices (int | Unset):
        exceeding (int | Unset):
    """

    result: list[ResultItem]
    day: datetime.date | Unset = UNSET
    policy: FairUsePolicy | Unset = UNSET
    devices: int | Unset = UNSET
    exceeding: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        day: str | Unset = UNSET
        if not isinstance(self.day, Unset):
            day = self.day.isoformat()

        policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.policy, Unset):
            policy = self.policy.to_dict()

        devices = self.devices

        exceeding = self.exceeding

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
            }
        )
        if day is not UNSET:
            field_dict["day"] = day
        if policy is not UNSET:
            field_dict["policy"] = policy
        if devices is not UNSET:
            field_dict["devices"] = devices
        if exceeding is not UNSET:
            field_dict["exceeding"] = exceeding

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fair_use_policy import FairUsePolicy  # noqa: PLC0415
        from ..models.result_item import ResultItem  # noqa: PLC0415

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = ResultItem.from_dict(result_item_data)

            result.append(result_item)

        _day = d.pop("day", UNSET)
        day: datetime.date | Unset
        if isinstance(_day, Unset):
            day = UNSET
        else:
            day = datetime.date.fromisoformat(_day)

        _policy = d.pop("policy", UNSET)
        policy: FairUsePolicy | Unset
        if isinstance(_policy, Unset):
            policy = UNSET
        else:
            policy = FairUsePolicy.from_dict(_policy)

        devices = d.pop("devices", UNSET)

        exceeding = d.pop("exceeding", UNSET)

        org_airtime = cls(
            result=result,
            day=day,
            policy=policy,
            devices=devices,
            exceeding=exceeding,
        )

        org_airtime.additional_properties = d
        return org_airtime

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
