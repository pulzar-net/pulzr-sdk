from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PutDeviceRetentionRequest")


@_attrs_define
class PutDeviceRetentionRequest:
    """
    Attributes:
        retention_hours (int | None):
    """

    retention_hours: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        retention_hours: int | None
        retention_hours = self.retention_hours

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "retentionHours": retention_hours,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_retention_hours(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        retention_hours = _parse_retention_hours(d.pop("retentionHours"))

        put_device_retention_request = cls(
            retention_hours=retention_hours,
        )

        put_device_retention_request.additional_properties = d
        return put_device_retention_request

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
