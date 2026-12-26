from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_transferred_out_data_to import DeviceTransferredOutDataTo
    from ..models.event_device import EventDevice


T = TypeVar("T", bound="DeviceTransferredOutData")


@_attrs_define
class DeviceTransferredOutData:
    """The device as it was here. No `device.deleted` is sent.

    Attributes:
        device (EventDevice): `data.device` in every device event. Any field but `devEui` may be null when it was not
            known at the time.
        to (DeviceTransferredOutDataTo):
        transfer (str): The transfer id.
    """

    device: EventDevice
    to: DeviceTransferredOutDataTo
    transfer: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device = self.device.to_dict()

        to = self.to.to_dict()

        transfer = self.transfer

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "to": to,
                "transfer": transfer,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_transferred_out_data_to import DeviceTransferredOutDataTo  # noqa: PLC0415
        from ..models.event_device import EventDevice  # noqa: PLC0415

        d = dict(src_dict)
        device = EventDevice.from_dict(d.pop("device"))

        to = DeviceTransferredOutDataTo.from_dict(d.pop("to"))

        transfer = d.pop("transfer")

        device_transferred_out_data = cls(
            device=device,
            to=to,
            transfer=transfer,
        )

        device_transferred_out_data.additional_properties = d
        return device_transferred_out_data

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
