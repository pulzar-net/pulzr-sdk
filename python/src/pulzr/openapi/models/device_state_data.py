from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.event_device import EventDevice


T = TypeVar("T", bound="DeviceStateData")


@_attrs_define
class DeviceStateData:
    """`device.offline` and `device.online`.

    Attributes:
        device (EventDevice): `data.device` in every device event. Any field but `devEui` may be null when it was not
            known at the time.
        last_seen (datetime.datetime | None):
        changed_at (datetime.datetime):
        offline_after_minutes (int | None): The application threshold that decided it.
    """

    device: EventDevice
    last_seen: datetime.datetime | None
    changed_at: datetime.datetime
    offline_after_minutes: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device.to_dict()

        last_seen: None | str
        if isinstance(self.last_seen, datetime.datetime):
            last_seen = self.last_seen.isoformat()
        else:
            last_seen = self.last_seen

        changed_at = self.changed_at.isoformat()

        offline_after_minutes: int | None
        offline_after_minutes = self.offline_after_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "lastSeen": last_seen,
                "changedAt": changed_at,
                "offlineAfterMinutes": offline_after_minutes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_device import EventDevice  # noqa: PLC0415

        d = dict(src_dict)
        device = EventDevice.from_dict(d.pop("device"))

        def _parse_last_seen(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen = _parse_last_seen(d.pop("lastSeen"))

        changed_at = datetime.datetime.fromisoformat(d.pop("changedAt"))

        def _parse_offline_after_minutes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        offline_after_minutes = _parse_offline_after_minutes(
            d.pop("offlineAfterMinutes")
        )

        device_state_data = cls(
            device=device,
            last_seen=last_seen,
            changed_at=changed_at,
            offline_after_minutes=offline_after_minutes,
        )

        device_state_data.additional_properties = d
        return device_state_data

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
