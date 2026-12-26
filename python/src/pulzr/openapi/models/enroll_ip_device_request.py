from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.enroll_ip_device_request_hw import EnrollIpDeviceRequestHw


T = TypeVar("T", bound="EnrollIpDeviceRequest")


@_attrs_define
class EnrollIpDeviceRequest:
    """
    Attributes:
        code (str):
        csr (str): PEM certificate request over a P-256 key made on the device. Its CN is ignored.
        eui (str | Unset): Optional. Without it, the EUI an IEEE-assigned hw.mac derives, or one from the locally
            administered range.
        hw (EnrollIpDeviceRequestHw | Unset):
    """

    code: str
    csr: str
    eui: str | Unset = UNSET
    hw: EnrollIpDeviceRequestHw | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        csr = self.csr

        eui = self.eui

        hw: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hw, Unset):
            hw = self.hw.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "csr": csr,
            }
        )
        if eui is not UNSET:
            field_dict["eui"] = eui
        if hw is not UNSET:
            field_dict["hw"] = hw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enroll_ip_device_request_hw import EnrollIpDeviceRequestHw  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        csr = d.pop("csr")

        eui = d.pop("eui", UNSET)

        _hw = d.pop("hw", UNSET)
        hw: EnrollIpDeviceRequestHw | Unset
        if isinstance(_hw, Unset):
            hw = UNSET
        else:
            hw = EnrollIpDeviceRequestHw.from_dict(_hw)

        enroll_ip_device_request = cls(
            code=code,
            csr=csr,
            eui=eui,
            hw=hw,
        )

        enroll_ip_device_request.additional_properties = d
        return enroll_ip_device_request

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
