from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.frame_time_source import FrameTimeSource, check_frame_time_source
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.frame_properties import FrameProperties


T = TypeVar("T", bound="Frame")


@_attrs_define
class Frame:
    """One item of a live frame or event stream.

    Attributes:
        id (str):
        time (datetime.datetime | None):
        time_source (FrameTimeSource):
        description (str):
        body (Any): The frame or event as JSON; `{raw}` when it would not parse.
        properties (FrameProperties):
        gateway_time (None | str | Unset): What the gateway claimed, only when it differs from `time`.
    """

    id: str
    time: datetime.datetime | None
    time_source: FrameTimeSource
    description: str
    body: Any
    properties: FrameProperties
    gateway_time: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        time: None | str
        if isinstance(self.time, datetime.datetime):
            time = self.time.isoformat()
        else:
            time = self.time

        time_source: str = self.time_source

        description = self.description

        body = self.body

        properties = self.properties.to_dict()

        gateway_time: None | str | Unset
        if isinstance(self.gateway_time, Unset):
            gateway_time = UNSET
        else:
            gateway_time = self.gateway_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "time": time,
                "timeSource": time_source,
                "description": description,
                "body": body,
                "properties": properties,
            }
        )
        if gateway_time is not UNSET:
            field_dict["gatewayTime"] = gateway_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.frame_properties import FrameProperties  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_time(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_type_0 = datetime.datetime.fromisoformat(data)

                return time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        time = _parse_time(d.pop("time"))

        time_source = check_frame_time_source(d.pop("timeSource"))

        description = d.pop("description")

        body = d.pop("body")

        properties = FrameProperties.from_dict(d.pop("properties"))

        def _parse_gateway_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_time = _parse_gateway_time(d.pop("gatewayTime", UNSET))

        frame = cls(
            id=id,
            time=time,
            time_source=time_source,
            description=description,
            body=body,
            properties=properties,
            gateway_time=gateway_time,
        )

        frame.additional_properties = d
        return frame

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
