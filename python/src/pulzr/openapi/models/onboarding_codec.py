from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.onboarding_codec_decoder import (
    OnboardingCodecDecoder,
    check_onboarding_codec_decoder,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_codec_field_schema import OnboardingCodecFieldSchema
    from ..models.test_vector import TestVector


T = TypeVar("T", bound="OnboardingCodec")


@_attrs_define
class OnboardingCodec:
    """
    Attributes:
        source (str | Unset):
        field_schema (OnboardingCodecFieldSchema | Unset):
        test_vectors (list[TestVector] | Unset):
        notes (str | Unset):
        decoder (OnboardingCodecDecoder | Unset):
    """

    source: str | Unset = UNSET
    field_schema: OnboardingCodecFieldSchema | Unset = UNSET
    test_vectors: list[TestVector] | Unset = UNSET
    notes: str | Unset = UNSET
    decoder: OnboardingCodecDecoder | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        field_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_schema, Unset):
            field_schema = self.field_schema.to_dict()

        test_vectors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.test_vectors, Unset):
            test_vectors = []
            for test_vectors_item_data in self.test_vectors:
                test_vectors_item = test_vectors_item_data.to_dict()
                test_vectors.append(test_vectors_item)

        notes = self.notes

        decoder: str | Unset = UNSET
        if not isinstance(self.decoder, Unset):
            decoder = self.decoder

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if field_schema is not UNSET:
            field_dict["fieldSchema"] = field_schema
        if test_vectors is not UNSET:
            field_dict["testVectors"] = test_vectors
        if notes is not UNSET:
            field_dict["notes"] = notes
        if decoder is not UNSET:
            field_dict["decoder"] = decoder

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_codec_field_schema import OnboardingCodecFieldSchema  # noqa: PLC0415
        from ..models.test_vector import TestVector  # noqa: PLC0415

        d = dict(src_dict)
        source = d.pop("source", UNSET)

        _field_schema = d.pop("fieldSchema", UNSET)
        field_schema: OnboardingCodecFieldSchema | Unset
        if isinstance(_field_schema, Unset):
            field_schema = UNSET
        else:
            field_schema = OnboardingCodecFieldSchema.from_dict(_field_schema)

        _test_vectors = d.pop("testVectors", UNSET)
        test_vectors: list[TestVector] | Unset = UNSET
        if _test_vectors is not UNSET:
            test_vectors = []
            for test_vectors_item_data in _test_vectors:
                test_vectors_item = TestVector.from_dict(test_vectors_item_data)

                test_vectors.append(test_vectors_item)

        notes = d.pop("notes", UNSET)

        _decoder = d.pop("decoder", UNSET)
        decoder: OnboardingCodecDecoder | Unset
        if isinstance(_decoder, Unset):
            decoder = UNSET
        else:
            decoder = check_onboarding_codec_decoder(_decoder)

        onboarding_codec = cls(
            source=source,
            field_schema=field_schema,
            test_vectors=test_vectors,
            notes=notes,
            decoder=decoder,
        )

        onboarding_codec.additional_properties = d
        return onboarding_codec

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
