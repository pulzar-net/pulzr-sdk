from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_fair_use_data_exceeded_item import (
    DeviceFairUseDataExceededItem,
    check_device_fair_use_data_exceeded_item,
)

if TYPE_CHECKING:
    from ..models.device_fair_use_data_policy import DeviceFairUseDataPolicy
    from ..models.device_fair_use_data_usage import DeviceFairUseDataUsage
    from ..models.event_device import EventDevice


T = TypeVar("T", bound="DeviceFairUseData")


@_attrs_define
class DeviceFairUseData:
    """At most once per device per UTC day. Nothing is dropped.

    Attributes:
        device (EventDevice): `data.device` in every device event. Any field but `devEui` may be null when it was not
            known at the time.
        day (datetime.date):
        exceeded (list[DeviceFairUseDataExceededItem]):
        usage (DeviceFairUseDataUsage):
        policy (DeviceFairUseDataPolicy):
    """

    device: EventDevice
    day: datetime.date
    exceeded: list[DeviceFairUseDataExceededItem]
    usage: DeviceFairUseDataUsage
    policy: DeviceFairUseDataPolicy
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device.to_dict()

        day = self.day.isoformat()

        exceeded = []
        for exceeded_item_data in self.exceeded:
            exceeded_item: str = exceeded_item_data
            exceeded.append(exceeded_item)

        usage = self.usage.to_dict()

        policy = self.policy.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "day": day,
                "exceeded": exceeded,
                "usage": usage,
                "policy": policy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_fair_use_data_policy import DeviceFairUseDataPolicy  # noqa: PLC0415
        from ..models.device_fair_use_data_usage import DeviceFairUseDataUsage  # noqa: PLC0415
        from ..models.event_device import EventDevice  # noqa: PLC0415

        d = dict(src_dict)
        device = EventDevice.from_dict(d.pop("device"))

        day = datetime.date.fromisoformat(d.pop("day"))

        exceeded = []
        _exceeded = d.pop("exceeded")
        for exceeded_item_data in _exceeded:
            exceeded_item = check_device_fair_use_data_exceeded_item(exceeded_item_data)

            exceeded.append(exceeded_item)

        usage = DeviceFairUseDataUsage.from_dict(d.pop("usage"))

        policy = DeviceFairUseDataPolicy.from_dict(d.pop("policy"))

        device_fair_use_data = cls(
            device=device,
            day=day,
            exceeded=exceeded,
            usage=usage,
            policy=policy,
        )

        device_fair_use_data.additional_properties = d
        return device_fair_use_data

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
