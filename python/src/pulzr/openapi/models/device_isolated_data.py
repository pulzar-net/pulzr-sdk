from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_isolated_data_radio import DeviceIsolatedDataRadio
    from ..models.event_device import EventDevice
    from ..models.event_gateway import EventGateway


T = TypeVar("T", bound="DeviceIsolatedData")


@_attrs_define
class DeviceIsolatedData:
    """`device.isolated` and `device.reconnected`.

    Attributes:
        device (EventDevice): `data.device` in every device event. Any field but `devEui` may be null when it was not
            known at the time.
        gateway (EventGateway):
        radio (DeviceIsolatedDataRadio):
        since (datetime.datetime): When the radio was unplugged.
        at (datetime.datetime | Unset): device.reconnected: when the radio came back.
    """

    device: EventDevice
    gateway: EventGateway
    radio: DeviceIsolatedDataRadio
    since: datetime.datetime
    at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device.to_dict()

        gateway = self.gateway.to_dict()

        radio = self.radio.to_dict()

        since = self.since.isoformat()

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "gateway": gateway,
                "radio": radio,
                "since": since,
            }
        )
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_isolated_data_radio import DeviceIsolatedDataRadio  # noqa: PLC0415
        from ..models.event_device import EventDevice  # noqa: PLC0415
        from ..models.event_gateway import EventGateway  # noqa: PLC0415

        d = dict(src_dict)
        device = EventDevice.from_dict(d.pop("device"))

        gateway = EventGateway.from_dict(d.pop("gateway"))

        radio = DeviceIsolatedDataRadio.from_dict(d.pop("radio"))

        since = datetime.datetime.fromisoformat(d.pop("since"))

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        device_isolated_data = cls(
            device=device,
            gateway=gateway,
            radio=radio,
            since=since,
            at=at,
        )

        device_isolated_data.additional_properties = d
        return device_isolated_data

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
