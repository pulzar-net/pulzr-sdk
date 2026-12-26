from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_device_streams_response_stream_reason_type_0 import (
    ListDeviceStreamsResponseStreamReasonType0,
    check_list_device_streams_response_stream_reason_type_0,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListDeviceStreamsResponseStream")


@_attrs_define
class ListDeviceStreamsResponseStream:
    """
    Attributes:
        stream (str | Unset):
        started_at (datetime.datetime | Unset):
        last_at (datetime.datetime | Unset):
        ended_at (datetime.datetime | None | Unset):
        reason (ListDeviceStreamsResponseStreamReasonType0 | None | Unset):
        gateway_id (str | Unset):
        batches (int | Unset):
        frames (int | Unset):
        bytes_ (int | Unset):
        decoded_batches (int | Unset):
    """

    stream: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    last_at: datetime.datetime | Unset = UNSET
    ended_at: datetime.datetime | None | Unset = UNSET
    reason: ListDeviceStreamsResponseStreamReasonType0 | None | Unset = UNSET
    gateway_id: str | Unset = UNSET
    batches: int | Unset = UNSET
    frames: int | Unset = UNSET
    bytes_: int | Unset = UNSET
    decoded_batches: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stream = self.stream

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        last_at: str | Unset = UNSET
        if not isinstance(self.last_at, Unset):
            last_at = self.last_at.isoformat()

        ended_at: None | str | Unset
        if isinstance(self.ended_at, Unset):
            ended_at = UNSET
        elif isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        elif isinstance(self.reason, str):
            reason = self.reason
        else:
            reason = self.reason

        gateway_id = self.gateway_id

        batches = self.batches

        frames = self.frames

        bytes_ = self.bytes_

        decoded_batches = self.decoded_batches

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stream is not UNSET:
            field_dict["stream"] = stream
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if last_at is not UNSET:
            field_dict["lastAt"] = last_at
        if ended_at is not UNSET:
            field_dict["endedAt"] = ended_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if batches is not UNSET:
            field_dict["batches"] = batches
        if frames is not UNSET:
            field_dict["frames"] = frames
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_
        if decoded_batches is not UNSET:
            field_dict["decodedBatches"] = decoded_batches

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stream = d.pop("stream", UNSET)

        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)

        _last_at = d.pop("lastAt", UNSET)
        last_at: datetime.datetime | Unset
        if isinstance(_last_at, Unset):
            last_at = UNSET
        else:
            last_at = datetime.datetime.fromisoformat(_last_at)

        def _parse_ended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        ended_at = _parse_ended_at(d.pop("endedAt", UNSET))

        def _parse_reason(
            data: object,
        ) -> ListDeviceStreamsResponseStreamReasonType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_0 = check_list_device_streams_response_stream_reason_type_0(
                    data
                )

                return reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListDeviceStreamsResponseStreamReasonType0 | None | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        gateway_id = d.pop("gatewayId", UNSET)

        batches = d.pop("batches", UNSET)

        frames = d.pop("frames", UNSET)

        bytes_ = d.pop("bytes", UNSET)

        decoded_batches = d.pop("decodedBatches", UNSET)

        list_device_streams_response_stream = cls(
            stream=stream,
            started_at=started_at,
            last_at=last_at,
            ended_at=ended_at,
            reason=reason,
            gateway_id=gateway_id,
            batches=batches,
            frames=frames,
            bytes_=bytes_,
            decoded_batches=decoded_batches,
        )

        list_device_streams_response_stream.additional_properties = d
        return list_device_streams_response_stream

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
