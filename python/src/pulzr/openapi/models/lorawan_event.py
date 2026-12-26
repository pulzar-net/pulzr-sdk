from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.lorawan_event_detail import LorawanEventDetail


T = TypeVar("T", bound="LorawanEvent")


@_attrs_define
class LorawanEvent:
    """
    Attributes:
        time (datetime.datetime):
        event (str): The LNS event: join, ack, txack, status, log, ...
        gateway_id (None | str):
        level (None | str): For a log event.
        device_name (None | str):
        detail (LorawanEventDetail):
    """

    time: datetime.datetime
    event: str
    gateway_id: None | str
    level: None | str
    device_name: None | str
    detail: LorawanEventDetail
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time.isoformat()

        event = self.event

        gateway_id: None | str
        gateway_id = self.gateway_id

        level: None | str
        level = self.level

        device_name: None | str
        device_name = self.device_name

        detail = self.detail.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "time": time,
                "event": event,
                "gatewayId": gateway_id,
                "level": level,
                "deviceName": device_name,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lorawan_event_detail import LorawanEventDetail  # noqa: PLC0415

        d = dict(src_dict)
        time = datetime.datetime.fromisoformat(d.pop("time"))

        event = d.pop("event")

        def _parse_gateway_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId"))

        def _parse_level(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        level = _parse_level(d.pop("level"))

        def _parse_device_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        device_name = _parse_device_name(d.pop("deviceName"))

        detail = LorawanEventDetail.from_dict(d.pop("detail"))

        lorawan_event = cls(
            time=time,
            event=event,
            gateway_id=gateway_id,
            level=level,
            device_name=device_name,
            detail=detail,
        )

        lorawan_event.additional_properties = d
        return lorawan_event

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
