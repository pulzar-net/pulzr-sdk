from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.list_all_devices_response_result_item import (
        ListAllDevicesResponseResultItem,
    )


T = TypeVar("T", bound="ListAllDevicesResponse")


@_attrs_define
class ListAllDevicesResponse:
    """
    Attributes:
        result (list[ListAllDevicesResponseResultItem]):
        total_count (int):
        fair_use (bool):
    """

    result: list[ListAllDevicesResponseResultItem]
    total_count: int
    fair_use: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        total_count = self.total_count

        fair_use = self.fair_use

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
                "totalCount": total_count,
                "fairUse": fair_use,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_all_devices_response_result_item import (
            ListAllDevicesResponseResultItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = ListAllDevicesResponseResultItem.from_dict(result_item_data)

            result.append(result_item)

        total_count = d.pop("totalCount")

        fair_use = d.pop("fairUse")

        list_all_devices_response = cls(
            result=result,
            total_count=total_count,
            fair_use=fair_use,
        )

        list_all_devices_response.additional_properties = d
        return list_all_devices_response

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
