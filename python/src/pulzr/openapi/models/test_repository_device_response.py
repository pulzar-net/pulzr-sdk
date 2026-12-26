from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.test_repository_device_response_result import (
        TestRepositoryDeviceResponseResult,
    )


T = TypeVar("T", bound="TestRepositoryDeviceResponse")


@_attrs_define
class TestRepositoryDeviceResponse:
    """
    Attributes:
        vendor (str):
        id (str):
        passed (int):
        failed (int):
        results (list[TestRepositoryDeviceResponseResult]): One per example, in order. `passed`, and `output`, `diffs`
            or `crash` to say why.
    """

    vendor: str
    id: str
    passed: int
    failed: int
    results: list[TestRepositoryDeviceResponseResult]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vendor = self.vendor

        id = self.id

        passed = self.passed

        failed = self.failed

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vendor": vendor,
                "id": id,
                "passed": passed,
                "failed": failed,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_repository_device_response_result import (
            TestRepositoryDeviceResponseResult,  # noqa: PLC0415
        )

        d = dict(src_dict)
        vendor = d.pop("vendor")

        id = d.pop("id")

        passed = d.pop("passed")

        failed = d.pop("failed")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = TestRepositoryDeviceResponseResult.from_dict(
                results_item_data
            )

            results.append(results_item)

        test_repository_device_response = cls(
            vendor=vendor,
            id=id,
            passed=passed,
            failed=failed,
            results=results,
        )

        test_repository_device_response.additional_properties = d
        return test_repository_device_response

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
