from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubscribeGatewayBleRequest")


@_attrs_define
class SubscribeGatewayBleRequest:
    """
    Attributes:
        service (str): 16-bit (180a) or 128-bit UUID.
        char (str): 16-bit (180a) or 128-bit UUID.
        seconds (int | Unset):  Default: 5.
        count (int | Unset):
        until_hex (str | Unset):
    """

    service: str
    char: str
    seconds: int | Unset = 5
    count: int | Unset = UNSET
    until_hex: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        service = self.service

        char = self.char

        seconds = self.seconds

        count = self.count

        until_hex = self.until_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "service": service,
                "char": char,
            }
        )
        if seconds is not UNSET:
            field_dict["seconds"] = seconds
        if count is not UNSET:
            field_dict["count"] = count
        if until_hex is not UNSET:
            field_dict["untilHex"] = until_hex

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service = d.pop("service")

        char = d.pop("char")

        seconds = d.pop("seconds", UNSET)

        count = d.pop("count", UNSET)

        until_hex = d.pop("untilHex", UNSET)

        subscribe_gateway_ble_request = cls(
            service=service,
            char=char,
            seconds=seconds,
            count=count,
            until_hex=until_hex,
        )

        subscribe_gateway_ble_request.additional_properties = d
        return subscribe_gateway_ble_request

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
