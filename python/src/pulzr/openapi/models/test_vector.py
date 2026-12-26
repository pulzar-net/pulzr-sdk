from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.test_vector_expect_type_0 import TestVectorExpectType0


T = TypeVar("T", bound="TestVector")


@_attrs_define
class TestVector:
    """
    Attributes:
        name (str):
        f_port (int):
        bytes_ (str): Lower-case hex, no separators.
        expect (None | TestVectorExpectType0 | Unset): Decoded fields to assert, or null when the payload must be
            refused.
    """

    name: str
    f_port: int
    bytes_: str
    expect: None | TestVectorExpectType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.test_vector_expect_type_0 import TestVectorExpectType0  # noqa: PLC0415

        name = self.name

        f_port = self.f_port

        bytes_ = self.bytes_

        expect: dict[str, Any] | None | Unset
        if isinstance(self.expect, Unset):
            expect = UNSET
        elif isinstance(self.expect, TestVectorExpectType0):
            expect = self.expect.to_dict()
        else:
            expect = self.expect

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "fPort": f_port,
                "bytes": bytes_,
            }
        )
        if expect is not UNSET:
            field_dict["expect"] = expect

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_vector_expect_type_0 import TestVectorExpectType0  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        f_port = d.pop("fPort")

        bytes_ = d.pop("bytes")

        def _parse_expect(data: object) -> None | TestVectorExpectType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expect_type_0 = TestVectorExpectType0.from_dict(data)

                return expect_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TestVectorExpectType0 | Unset, data)

        expect = _parse_expect(d.pop("expect", UNSET))

        test_vector = cls(
            name=name,
            f_port=f_port,
            bytes_=bytes_,
            expect=expect,
        )

        test_vector.additional_properties = d
        return test_vector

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
