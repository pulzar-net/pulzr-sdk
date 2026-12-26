from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_health import DeviceHealth


T = TypeVar("T", bound="ListDeviceHealthResponse")


@_attrs_define
class ListDeviceHealthResponse:
    """
    Attributes:
        online (int):
        offline (int):
        result (list[DeviceHealth]):
    """

    online: int
    offline: int
    result: list[DeviceHealth]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        online = self.online

        offline = self.offline

        result = []
        for result_item_data in self.result:
            result_item = result_item_data.to_dict()
            result.append(result_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "online": online,
                "offline": offline,
                "result": result,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_health import DeviceHealth  # noqa: PLC0415

        d = dict(src_dict)
        online = d.pop("online")

        offline = d.pop("offline")

        result = []
        _result = d.pop("result")
        for result_item_data in _result:
            result_item = DeviceHealth.from_dict(result_item_data)

            result.append(result_item)

        list_device_health_response = cls(
            online=online,
            offline=offline,
            result=result,
        )

        list_device_health_response.additional_properties = d
        return list_device_health_response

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
