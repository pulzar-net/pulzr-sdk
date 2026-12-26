from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReleaseDeviceRequest")


@_attrs_define
class ReleaseDeviceRequest:
    """
    Attributes:
        confirm (str): The DevEUI, typed back.
        app_key (str | Unset):
        valid_days (int | Unset):
    """

    confirm: str
    app_key: str | Unset = UNSET
    valid_days: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        confirm = self.confirm

        app_key = self.app_key

        valid_days = self.valid_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "confirm": confirm,
            }
        )
        if app_key is not UNSET:
            field_dict["appKey"] = app_key
        if valid_days is not UNSET:
            field_dict["validDays"] = valid_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirm = d.pop("confirm")

        app_key = d.pop("appKey", UNSET)

        valid_days = d.pop("validDays", UNSET)

        release_device_request = cls(
            confirm=confirm,
            app_key=app_key,
            valid_days=valid_days,
        )

        release_device_request.additional_properties = d
        return release_device_request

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
