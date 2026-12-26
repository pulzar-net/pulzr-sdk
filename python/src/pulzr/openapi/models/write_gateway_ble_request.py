from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WriteGatewayBleRequest")


@_attrs_define
class WriteGatewayBleRequest:
    """
    Attributes:
        service (str): 16-bit (180a) or 128-bit UUID.
        char (str): 16-bit (180a) or 128-bit UUID.
        hex_ (str | Unset):
        base64 (str | Unset):
        response (bool | Unset):  Default: False.
    """

    service: str
    char: str
    hex_: str | Unset = UNSET
    base64: str | Unset = UNSET
    response: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        service = self.service

        char = self.char

        hex_ = self.hex_

        base64 = self.base64

        response = self.response

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "service": service,
                "char": char,
            }
        )
        if hex_ is not UNSET:
            field_dict["hex"] = hex_
        if base64 is not UNSET:
            field_dict["base64"] = base64
        if response is not UNSET:
            field_dict["response"] = response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service = d.pop("service")

        char = d.pop("char")

        hex_ = d.pop("hex", UNSET)

        base64 = d.pop("base64", UNSET)

        response = d.pop("response", UNSET)

        write_gateway_ble_request = cls(
            service=service,
            char=char,
            hex_=hex_,
            base64=base64,
            response=response,
        )

        write_gateway_ble_request.additional_properties = d
        return write_gateway_ble_request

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
