from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_device_catalogs_response_result_item import (
        ListDeviceCatalogsResponseResultItem,
    )


T = TypeVar("T", bound="ListDeviceCatalogsResponse")


@_attrs_define
class ListDeviceCatalogsResponse:
    """
    Attributes:
        result (list[ListDeviceCatalogsResponseResultItem]):
        default (str | Unset):
    """

    result: list[ListDeviceCatalogsResponseResultItem]
    default: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        default = self.default

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
            }
        )
        if default is not UNSET:
            field_dict["default"] = default

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_device_catalogs_response_result_item import (
            ListDeviceCatalogsResponseResultItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = ListDeviceCatalogsResponseResultItem.from_dict(
                result_item_data
            )

            result.append(result_item)

        default = d.pop("default", UNSET)

        list_device_catalogs_response = cls(
            result=result,
            default=default,
        )

        list_device_catalogs_response.additional_properties = d
        return list_device_catalogs_response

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
