from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.test_vector import TestVector


T = TypeVar("T", bound="CodecSave")


@_attrs_define
class CodecSave:
    """
    Attributes:
        source (str):
        test_vectors (list[TestVector] | Unset):
        message (str | Unset):  Default: 'Edited in the console'.
        label (str | Unset):
    """

    source: str
    test_vectors: list[TestVector] | Unset = UNSET
    message: str | Unset = "Edited in the console"
    label: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        test_vectors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.test_vectors, Unset):
            test_vectors = []
            for test_vectors_item_data in self.test_vectors:
                test_vectors_item = test_vectors_item_data.to_dict()
                test_vectors.append(test_vectors_item)

        message = self.message

        label = self.label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
            }
        )
        if test_vectors is not UNSET:
            field_dict["testVectors"] = test_vectors
        if message is not UNSET:
            field_dict["message"] = message
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_vector import TestVector  # noqa: PLC0415

        d = dict(src_dict)
        source = d.pop("source")

        _test_vectors = d.pop("testVectors", UNSET)
        test_vectors: list[TestVector] | Unset = UNSET
        if _test_vectors is not UNSET:
            test_vectors = []
            for test_vectors_item_data in _test_vectors:
                test_vectors_item = TestVector.from_dict(test_vectors_item_data)

                test_vectors.append(test_vectors_item)

        message = d.pop("message", UNSET)

        label = d.pop("label", UNSET)

        codec_save = cls(
            source=source,
            test_vectors=test_vectors,
            message=message,
            label=label,
        )

        codec_save.additional_properties = d
        return codec_save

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
