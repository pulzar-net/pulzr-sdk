from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.event_gateway import EventGateway
    from ..models.radio_change_data_radio import RadioChangeDataRadio


T = TypeVar("T", bound="RadioChangeData")


@_attrs_define
class RadioChangeData:
    """`radio.detected`, `radio.missing`, `radio.returned` and `radio.failed`.

    Attributes:
        gateway (EventGateway):
        radio (RadioChangeDataRadio):
        carries_network (bool): A Zigbee or Z-Wave network runs on it.
        summary (str):
        at (datetime.datetime):
    """

    gateway: EventGateway
    radio: RadioChangeDataRadio
    carries_network: bool
    summary: str
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway = self.gateway.to_dict()

        radio = self.radio.to_dict()

        carries_network = self.carries_network

        summary = self.summary

        at = self.at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gateway": gateway,
                "radio": radio,
                "carriesNetwork": carries_network,
                "summary": summary,
                "at": at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_gateway import EventGateway  # noqa: PLC0415
        from ..models.radio_change_data_radio import RadioChangeDataRadio  # noqa: PLC0415

        d = dict(src_dict)
        gateway = EventGateway.from_dict(d.pop("gateway"))

        radio = RadioChangeDataRadio.from_dict(d.pop("radio"))

        carries_network = d.pop("carriesNetwork")

        summary = d.pop("summary")

        at = datetime.datetime.fromisoformat(d.pop("at"))

        radio_change_data = cls(
            gateway=gateway,
            radio=radio,
            carries_network=carries_network,
            summary=summary,
            at=at,
        )

        radio_change_data.additional_properties = d
        return radio_change_data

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
