from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.codec_sample_decoded_type_0 import CodecSampleDecodedType0


T = TypeVar("T", bound="CodecSample")


@_attrs_define
class CodecSample:
    """
    Attributes:
        name (str):
        dev_eui (str):
        f_port (int):
        bytes_ (str): Hex.
        received_at (datetime.datetime):
        decoded (CodecSampleDecodedType0 | None):
    """

    name: str
    dev_eui: str
    f_port: int
    bytes_: str
    received_at: datetime.datetime
    decoded: CodecSampleDecodedType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.codec_sample_decoded_type_0 import CodecSampleDecodedType0  # noqa: PLC0415

        name = self.name

        dev_eui = self.dev_eui

        f_port = self.f_port

        bytes_ = self.bytes_

        received_at = self.received_at.isoformat()

        decoded: dict[str, Any] | None
        if isinstance(self.decoded, CodecSampleDecodedType0):
            decoded = self.decoded.to_dict()
        else:
            decoded = self.decoded

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "devEui": dev_eui,
                "fPort": f_port,
                "bytes": bytes_,
                "receivedAt": received_at,
                "decoded": decoded,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.codec_sample_decoded_type_0 import CodecSampleDecodedType0  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        dev_eui = d.pop("devEui")

        f_port = d.pop("fPort")

        bytes_ = d.pop("bytes")

        received_at = datetime.datetime.fromisoformat(d.pop("receivedAt"))

        def _parse_decoded(data: object) -> CodecSampleDecodedType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                decoded_type_0 = CodecSampleDecodedType0.from_dict(data)

                return decoded_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CodecSampleDecodedType0 | None, data)

        decoded = _parse_decoded(d.pop("decoded"))

        codec_sample = cls(
            name=name,
            dev_eui=dev_eui,
            f_port=f_port,
            bytes_=bytes_,
            received_at=received_at,
            decoded=decoded,
        )

        codec_sample.additional_properties = d
        return codec_sample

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
