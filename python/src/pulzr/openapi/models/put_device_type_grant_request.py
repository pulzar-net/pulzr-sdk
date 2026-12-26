from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.put_device_type_grant_request_level import (
    PutDeviceTypeGrantRequestLevel,
    check_put_device_type_grant_request_level,
)

T = TypeVar("T", bound="PutDeviceTypeGrantRequest")


@_attrs_define
class PutDeviceTypeGrantRequest:
    """
    Attributes:
        level (PutDeviceTypeGrantRequestLevel):
    """

    level: PutDeviceTypeGrantRequestLevel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level: str = self.level

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        level = check_put_device_type_grant_request_level(d.pop("level"))

        put_device_type_grant_request = cls(
            level=level,
        )

        put_device_type_grant_request.additional_properties = d
        return put_device_type_grant_request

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
