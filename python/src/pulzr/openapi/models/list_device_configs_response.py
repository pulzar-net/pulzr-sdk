from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.list_device_configs_response_schemas import (
        ListDeviceConfigsResponseSchemas,
    )
    from ..models.result_item_3 import ResultItem3


T = TypeVar("T", bound="ListDeviceConfigsResponse")


@_attrs_define
class ListDeviceConfigsResponse:
    """
    Attributes:
        result (list[ResultItem3]):
        schemas (ListDeviceConfigsResponseSchemas):
    """

    result: list[ResultItem3]
    schemas: ListDeviceConfigsResponseSchemas
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        schemas = self.schemas.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
                "schemas": schemas,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_device_configs_response_schemas import (
            ListDeviceConfigsResponseSchemas,  # noqa: PLC0415
        )
        from ..models.result_item_3 import ResultItem3  # noqa: PLC0415

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = ResultItem3.from_dict(result_item_data)

            result.append(result_item)

        schemas = ListDeviceConfigsResponseSchemas.from_dict(d.pop("schemas"))

        list_device_configs_response = cls(
            result=result,
            schemas=schemas,
        )

        list_device_configs_response.additional_properties = d
        return list_device_configs_response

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
