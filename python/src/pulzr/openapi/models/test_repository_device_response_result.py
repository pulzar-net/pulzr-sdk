from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TestRepositoryDeviceResponseResult")


@_attrs_define
class TestRepositoryDeviceResponseResult:
    """
    Attributes:
        name (str | Unset):
        passed (bool | Unset):
        output (Any | Unset):
        diffs (list[Any] | Unset):
        crash (str | Unset):
    """

    name: str | Unset = UNSET
    passed: bool | Unset = UNSET
    output: Any | Unset = UNSET
    diffs: list[Any] | Unset = UNSET
    crash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        passed = self.passed

        output = self.output

        diffs: list[Any] | Unset = UNSET
        if not isinstance(self.diffs, Unset):
            diffs = self.diffs

        crash = self.crash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if passed is not UNSET:
            field_dict["passed"] = passed
        if output is not UNSET:
            field_dict["output"] = output
        if diffs is not UNSET:
            field_dict["diffs"] = diffs
        if crash is not UNSET:
            field_dict["crash"] = crash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        passed = d.pop("passed", UNSET)

        output = d.pop("output", UNSET)

        diffs = cast(list[Any], d.pop("diffs", UNSET))

        crash = d.pop("crash", UNSET)

        test_repository_device_response_result = cls(
            name=name,
            passed=passed,
            output=output,
            diffs=diffs,
            crash=crash,
        )

        test_repository_device_response_result.additional_properties = d
        return test_repository_device_response_result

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
