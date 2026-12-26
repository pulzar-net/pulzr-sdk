from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_type import DeviceType


T = TypeVar("T", bound="AdoptRepositoryDeviceResponse409")


@_attrs_define
class AdoptRepositoryDeviceResponse409:
    """
    Attributes:
        error (str):
        device_type (DeviceType):
    """

    error: str
    device_type: DeviceType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        device_type = self.device_type.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "error": error,
                "deviceType": device_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_type import DeviceType  # noqa: PLC0415

        d = dict(src_dict)
        error = d.pop("error")

        device_type = DeviceType.from_dict(d.pop("deviceType"))

        adopt_repository_device_response_409 = cls(
            error=error,
            device_type=device_type,
        )

        adopt_repository_device_response_409.additional_properties = d
        return adopt_repository_device_response_409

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
