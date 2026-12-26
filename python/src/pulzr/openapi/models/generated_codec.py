from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_usage import AiUsage
    from ..models.generated_codec_field_schema import GeneratedCodecFieldSchema
    from ..models.test_vector import TestVector


T = TypeVar("T", bound="GeneratedCodec")


@_attrs_define
class GeneratedCodec:
    """
    Attributes:
        source (str):
        field_schema (GeneratedCodecFieldSchema): `quantity` and `channel` are "" when the model was not certain.
        test_vectors (list[TestVector]):
        notes (str): Assumptions, and what the datasheet left ambiguous.
        usage (AiUsage | Unset):
    """

    source: str
    field_schema: GeneratedCodecFieldSchema
    test_vectors: list[TestVector]
    notes: str
    usage: AiUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        field_schema = self.field_schema.to_dict()

        test_vectors = []
        for test_vectors_item_data in self.test_vectors:
            test_vectors_item = test_vectors_item_data.to_dict()
            test_vectors.append(test_vectors_item)

        notes = self.notes

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "fieldSchema": field_schema,
                "testVectors": test_vectors,
                "notes": notes,
            }
        )
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ai_usage import AiUsage  # noqa: PLC0415
        from ..models.generated_codec_field_schema import GeneratedCodecFieldSchema  # noqa: PLC0415
        from ..models.test_vector import TestVector  # noqa: PLC0415

        d = dict(src_dict)
        source = d.pop("source")

        field_schema = GeneratedCodecFieldSchema.from_dict(d.pop("fieldSchema"))

        test_vectors = []
        _test_vectors = d.pop("testVectors")
        for test_vectors_item_data in _test_vectors:
            test_vectors_item = TestVector.from_dict(test_vectors_item_data)

            test_vectors.append(test_vectors_item)

        notes = d.pop("notes")

        _usage = d.pop("usage", UNSET)
        usage: AiUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = AiUsage.from_dict(_usage)

        generated_codec = cls(
            source=source,
            field_schema=field_schema,
            test_vectors=test_vectors,
            notes=notes,
            usage=usage,
        )

        generated_codec.additional_properties = d
        return generated_codec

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
