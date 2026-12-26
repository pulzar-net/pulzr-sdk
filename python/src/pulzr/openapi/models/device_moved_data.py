from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_device import EventDevice
    from ..models.event_gateway import EventGateway


T = TypeVar("T", bound="DeviceMovedData")


@_attrs_define
class DeviceMovedData:
    """`device.heard_elsewhere` and `device.moved`.

    Attributes:
        device (EventDevice): `data.device` in every device event. Any field but `devEui` may be null when it was not
            known at the time.
        gateway (EventGateway):
        from_ (EventGateway | None | Unset): The gateway it spoke through before.
        by (str | Unset): device.moved: who moved it.
    """

    device: EventDevice
    gateway: EventGateway
    from_: EventGateway | None | Unset = UNSET
    by: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.event_gateway import EventGateway  # noqa: PLC0415

        device = self.device.to_dict()

        gateway = self.gateway.to_dict()

        from_: dict[str, Any] | None | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        elif isinstance(self.from_, EventGateway):
            from_ = self.from_.to_dict()
        else:
            from_ = self.from_

        by = self.by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "gateway": gateway,
            }
        )
        if from_ is not UNSET:
            field_dict["from"] = from_
        if by is not UNSET:
            field_dict["by"] = by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_device import EventDevice  # noqa: PLC0415
        from ..models.event_gateway import EventGateway  # noqa: PLC0415

        d = dict(src_dict)
        device = EventDevice.from_dict(d.pop("device"))

        gateway = EventGateway.from_dict(d.pop("gateway"))

        def _parse_from_(data: object) -> EventGateway | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                from_type_0 = EventGateway.from_dict(data)

                return from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EventGateway | None | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))

        by = d.pop("by", UNSET)

        device_moved_data = cls(
            device=device,
            gateway=gateway,
            from_=from_,
            by=by,
        )

        device_moved_data.additional_properties = d
        return device_moved_data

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
