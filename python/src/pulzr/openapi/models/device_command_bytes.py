from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_command_bytes_size import (
    DeviceCommandBytesSize,
    check_device_command_bytes_size,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceCommandBytes")


@_attrs_define
class DeviceCommandBytes:
    """
    Attributes:
        param (str | Unset):
        size (DeviceCommandBytesSize | Unset):
    """

    param: str | Unset = UNSET
    size: DeviceCommandBytesSize | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        param = self.param

        size: int | Unset = UNSET
        if not isinstance(self.size, Unset):
            size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if param is not UNSET:
            field_dict["param"] = param
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        param = d.pop("param", UNSET)

        _size = d.pop("size", UNSET)
        size: DeviceCommandBytesSize | Unset
        if isinstance(_size, Unset):
            size = UNSET
        else:
            size = check_device_command_bytes_size(_size)

        device_command_bytes = cls(
            param=param,
            size=size,
        )

        device_command_bytes.additional_properties = d
        return device_command_bytes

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
