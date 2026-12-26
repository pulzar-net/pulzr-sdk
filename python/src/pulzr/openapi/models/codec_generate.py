from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.codec_generate_sample_payload import CodecGenerateSamplePayload


T = TypeVar("T", bound="CodecGenerate")


@_attrs_define
class CodecGenerate:
    """
    Attributes:
        datasheet (str): Payload documentation as text.
        vendor (str | Unset):
        model (str | Unset):
        sample_payloads (list[CodecGenerateSamplePayload] | Unset):
        existing_source (str | Unset): A codec to revise rather than start over.
        device_type_id (UUID | Unset): The type whose codec this is. Refused when the org may only use it.
    """

    datasheet: str
    vendor: str | Unset = UNSET
    model: str | Unset = UNSET
    sample_payloads: list[CodecGenerateSamplePayload] | Unset = UNSET
    existing_source: str | Unset = UNSET
    device_type_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        datasheet = self.datasheet

        vendor = self.vendor

        model = self.model

        sample_payloads: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sample_payloads, Unset):
            sample_payloads = []
            for sample_payloads_item_data in self.sample_payloads:
                sample_payloads_item = sample_payloads_item_data.to_dict()
                sample_payloads.append(sample_payloads_item)

        existing_source = self.existing_source

        device_type_id: str | Unset = UNSET
        if not isinstance(self.device_type_id, Unset):
            device_type_id = str(self.device_type_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "datasheet": datasheet,
            }
        )
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if sample_payloads is not UNSET:
            field_dict["samplePayloads"] = sample_payloads
        if existing_source is not UNSET:
            field_dict["existingSource"] = existing_source
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.codec_generate_sample_payload import CodecGenerateSamplePayload  # noqa: PLC0415

        d = dict(src_dict)
        datasheet = d.pop("datasheet")

        vendor = d.pop("vendor", UNSET)

        model = d.pop("model", UNSET)

        _sample_payloads = d.pop("samplePayloads", UNSET)
        sample_payloads: list[CodecGenerateSamplePayload] | Unset = UNSET
        if _sample_payloads is not UNSET:
            sample_payloads = []
            for sample_payloads_item_data in _sample_payloads:
                sample_payloads_item = CodecGenerateSamplePayload.from_dict(
                    sample_payloads_item_data
                )

                sample_payloads.append(sample_payloads_item)

        existing_source = d.pop("existingSource", UNSET)

        _device_type_id = d.pop("deviceTypeId", UNSET)
        device_type_id: UUID | Unset
        if isinstance(_device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = UUID(_device_type_id)

        codec_generate = cls(
            datasheet=datasheet,
            vendor=vendor,
            model=model,
            sample_payloads=sample_payloads,
            existing_source=existing_source,
            device_type_id=device_type_id,
        )

        codec_generate.additional_properties = d
        return codec_generate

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
