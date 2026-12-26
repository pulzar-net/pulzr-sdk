from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_enrollment import DeviceEnrollment
    from ..models.result_item_2 import ResultItem2


T = TypeVar("T", bound="ListIpDevicesResponse")


@_attrs_define
class ListIpDevicesResponse:
    """
    Attributes:
        result (list[ResultItem2]):
        enrollments (list[DeviceEnrollment]):
    """

    result: list[ResultItem2]
    enrollments: list[DeviceEnrollment]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        enrollments = []
        for enrollments_item_data in self.enrollments:
            enrollments_item = enrollments_item_data.to_dict()
            enrollments.append(enrollments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
                "enrollments": enrollments,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_enrollment import DeviceEnrollment  # noqa: PLC0415
        from ..models.result_item_2 import ResultItem2  # noqa: PLC0415

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = ResultItem2.from_dict(result_item_data)

            result.append(result_item)

        enrollments = []
        _enrollments = d.pop("enrollments")
        for enrollments_item_data in _enrollments:
            enrollments_item = DeviceEnrollment.from_dict(enrollments_item_data)

            enrollments.append(enrollments_item)

        list_ip_devices_response = cls(
            result=result,
            enrollments=enrollments,
        )

        list_ip_devices_response.additional_properties = d
        return list_ip_devices_response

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
