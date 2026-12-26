from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_range_test_vectors_item import (
        RepositoryRangeTestVectorsItem,
    )


T = TypeVar("T", bound="RepositoryRange")


@_attrs_define
class RepositoryRange:
    """
    Attributes:
        min_ (float | Unset):
        max_ (float | Unset):
        vendor_name (str | Unset): The vendor's display name.
        test_vectors (list[RepositoryRangeTestVectorsItem] | Unset): `examples` as codec test vectors (`name`, `fPort`,
            hex `bytes`, `expect`): what the console runs before adopting, and what an adopted type's first revision commits
            as `tests.json`.
    """

    min_: float | Unset = UNSET
    max_: float | Unset = UNSET
    vendor_name: str | Unset = UNSET
    test_vectors: list[RepositoryRangeTestVectorsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        min_ = self.min_

        max_ = self.max_

        vendor_name = self.vendor_name

        test_vectors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.test_vectors, Unset):
            test_vectors = []
            for test_vectors_item_data in self.test_vectors:
                test_vectors_item = test_vectors_item_data.to_dict()
                test_vectors.append(test_vectors_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if min_ is not UNSET:
            field_dict["min"] = min_
        if max_ is not UNSET:
            field_dict["max"] = max_
        if vendor_name is not UNSET:
            field_dict["vendorName"] = vendor_name
        if test_vectors is not UNSET:
            field_dict["testVectors"] = test_vectors

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_range_test_vectors_item import (
            RepositoryRangeTestVectorsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        min_ = d.pop("min", UNSET)

        max_ = d.pop("max", UNSET)

        vendor_name = d.pop("vendorName", UNSET)

        _test_vectors = d.pop("testVectors", UNSET)
        test_vectors: list[RepositoryRangeTestVectorsItem] | Unset = UNSET
        if _test_vectors is not UNSET:
            test_vectors = []
            for test_vectors_item_data in _test_vectors:
                test_vectors_item = RepositoryRangeTestVectorsItem.from_dict(
                    test_vectors_item_data
                )

                test_vectors.append(test_vectors_item)

        repository_range = cls(
            min_=min_,
            max_=max_,
            vendor_name=vendor_name,
            test_vectors=test_vectors,
        )

        repository_range.additional_properties = d
        return repository_range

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
