from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.propose_ip_device_settings_request_values import (
        ProposeIpDeviceSettingsRequestValues,
    )


T = TypeVar("T", bound="ProposeIpDeviceSettingsRequest")


@_attrs_define
class ProposeIpDeviceSettingsRequest:
    """
    Attributes:
        values (ProposeIpDeviceSettingsRequestValues):
    """

    values: ProposeIpDeviceSettingsRequestValues
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        values = self.values.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.propose_ip_device_settings_request_values import (
            ProposeIpDeviceSettingsRequestValues,  # noqa: PLC0415
        )

        d = dict(src_dict)
        values = ProposeIpDeviceSettingsRequestValues.from_dict(d.pop("values"))

        propose_ip_device_settings_request = cls(
            values=values,
        )

        propose_ip_device_settings_request.additional_properties = d
        return propose_ip_device_settings_request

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
