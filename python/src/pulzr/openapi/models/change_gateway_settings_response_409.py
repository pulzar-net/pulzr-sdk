from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChangeGatewaySettingsResponse409")


@_attrs_define
class ChangeGatewaySettingsResponse409:
    """
    Attributes:
        error (str | Unset):
        cellular (bool | Unset):
        bytes_ (int | Unset):
    """

    error: str | Unset = UNSET
    cellular: bool | Unset = UNSET
    bytes_: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        error = self.error

        cellular = self.cellular

        bytes_ = self.bytes_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error is not UNSET:
            field_dict["error"] = error
        if cellular is not UNSET:
            field_dict["cellular"] = cellular
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error = d.pop("error", UNSET)

        cellular = d.pop("cellular", UNSET)

        bytes_ = d.pop("bytes", UNSET)

        change_gateway_settings_response_409 = cls(
            error=error,
            cellular=cellular,
            bytes_=bytes_,
        )

        change_gateway_settings_response_409.additional_properties = d
        return change_gateway_settings_response_409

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
