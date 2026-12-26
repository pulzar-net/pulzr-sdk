from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_gateway_devices_response_result_item import (
        GetGatewayDevicesResponseResultItem,
    )
    from ..models.get_gateway_devices_response_silent_item import (
        GetGatewayDevicesResponseSilentItem,
    )


T = TypeVar("T", bound="GetGatewayDevicesResponse")


@_attrs_define
class GetGatewayDevicesResponse:
    """
    Attributes:
        result (list[GetGatewayDevicesResponseResultItem]):
        silent (list[GetGatewayDevicesResponseSilentItem]):
        days (int):
    """

    result: list[GetGatewayDevicesResponseResultItem]
    silent: list[GetGatewayDevicesResponseSilentItem]
    days: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        silent = []
        for silent_item_data in self.silent:
            silent_item = silent_item_data.to_dict()
            silent.append(silent_item)

        days = self.days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
                "silent": silent,
                "days": days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_gateway_devices_response_result_item import (
            GetGatewayDevicesResponseResultItem,  # noqa: PLC0415
        )
        from ..models.get_gateway_devices_response_silent_item import (
            GetGatewayDevicesResponseSilentItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = GetGatewayDevicesResponseResultItem.from_dict(
                result_item_data
            )

            result.append(result_item)

        silent = []
        _silent = d.pop("silent")
        for silent_item_data in _silent:
            silent_item = GetGatewayDevicesResponseSilentItem.from_dict(
                silent_item_data
            )

            silent.append(silent_item)

        days = d.pop("days")

        get_gateway_devices_response = cls(
            result=result,
            silent=silent,
            days=days,
        )

        get_gateway_devices_response.additional_properties = d
        return get_gateway_devices_response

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
