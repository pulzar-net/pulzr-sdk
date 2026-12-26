from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnrollIpDeviceRequestHw")


@_attrs_define
class EnrollIpDeviceRequestHw:
    """
    Attributes:
        model (str | Unset):
        mac (str | Unset):
        fw (str | Unset):
    """

    model: str | Unset = UNSET
    mac: str | Unset = UNSET
    fw: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        mac = self.mac

        fw = self.fw

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if model is not UNSET:
            field_dict["model"] = model
        if mac is not UNSET:
            field_dict["mac"] = mac
        if fw is not UNSET:
            field_dict["fw"] = fw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        model = d.pop("model", UNSET)

        mac = d.pop("mac", UNSET)

        fw = d.pop("fw", UNSET)

        enroll_ip_device_request_hw = cls(
            model=model,
            mac=mac,
            fw=fw,
        )

        enroll_ip_device_request_hw.additional_properties = d
        return enroll_ip_device_request_hw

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
