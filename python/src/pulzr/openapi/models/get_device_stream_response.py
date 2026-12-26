from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_device_stream_response_batch import GetDeviceStreamResponseBatch
    from ..models.get_device_stream_response_end_type_0 import (
        GetDeviceStreamResponseEndType0,
    )


T = TypeVar("T", bound="GetDeviceStreamResponse")


@_attrs_define
class GetDeviceStreamResponse:
    """
    Attributes:
        stream (str | Unset):
        batches (list[GetDeviceStreamResponseBatch] | Unset):
        next_ (int | None | Unset):
        end (GetDeviceStreamResponseEndType0 | None | Unset):
    """

    stream: str | Unset = UNSET
    batches: list[GetDeviceStreamResponseBatch] | Unset = UNSET
    next_: int | None | Unset = UNSET
    end: GetDeviceStreamResponseEndType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_device_stream_response_end_type_0 import (
            GetDeviceStreamResponseEndType0,  # noqa: PLC0415
        )

        stream = self.stream

        batches: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.batches, Unset):
            batches = []
            for batches_item_data in self.batches:
                batches_item = batches_item_data.to_dict()
                batches.append(batches_item)

        next_: int | None | Unset
        if isinstance(self.next_, Unset):
            next_ = UNSET
        else:
            next_ = self.next_

        end: dict[str, Any] | None | Unset
        if isinstance(self.end, Unset):
            end = UNSET
        elif isinstance(self.end, GetDeviceStreamResponseEndType0):
            end = self.end.to_dict()
        else:
            end = self.end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stream is not UNSET:
            field_dict["stream"] = stream
        if batches is not UNSET:
            field_dict["batches"] = batches
        if next_ is not UNSET:
            field_dict["next"] = next_
        if end is not UNSET:
            field_dict["end"] = end

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_device_stream_response_batch import (
            GetDeviceStreamResponseBatch,  # noqa: PLC0415
        )
        from ..models.get_device_stream_response_end_type_0 import (
            GetDeviceStreamResponseEndType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        stream = d.pop("stream", UNSET)

        _batches = d.pop("batches", UNSET)
        batches: list[GetDeviceStreamResponseBatch] | Unset = UNSET
        if _batches is not UNSET:
            batches = []
            for batches_item_data in _batches:
                batches_item = GetDeviceStreamResponseBatch.from_dict(batches_item_data)

                batches.append(batches_item)

        def _parse_next_(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        next_ = _parse_next_(d.pop("next", UNSET))

        def _parse_end(data: object) -> GetDeviceStreamResponseEndType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                end_type_0 = GetDeviceStreamResponseEndType0.from_dict(data)

                return end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetDeviceStreamResponseEndType0 | None | Unset, data)

        end = _parse_end(d.pop("end", UNSET))

        get_device_stream_response = cls(
            stream=stream,
            batches=batches,
            next_=next_,
            end=end,
        )

        get_device_stream_response.additional_properties = d
        return get_device_stream_response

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
