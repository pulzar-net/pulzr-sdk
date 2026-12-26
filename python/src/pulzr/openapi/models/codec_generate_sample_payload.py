from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CodecGenerateSamplePayload")


@_attrs_define
class CodecGenerateSamplePayload:
    """
    Attributes:
        f_port (int | Unset):
        bytes_ (str | Unset):
    """

    f_port: int | Unset = UNSET
    bytes_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        f_port = self.f_port

        bytes_ = self.bytes_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if f_port is not UNSET:
            field_dict["fPort"] = f_port
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        f_port = d.pop("fPort", UNSET)

        bytes_ = d.pop("bytes", UNSET)

        codec_generate_sample_payload = cls(
            f_port=f_port,
            bytes_=bytes_,
        )

        codec_generate_sample_payload.additional_properties = d
        return codec_generate_sample_payload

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
