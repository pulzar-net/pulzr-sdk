from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VpnDeviceMonth")


@_attrs_define
class VpnDeviceMonth:
    """This month's VPN data (UTC), what the plan's allowance counts. Only in the list.

    Attributes:
        rx_bytes (int | Unset): Sent by the device.
        tx_bytes (int | Unset): Sent to the device.
    """

    rx_bytes: int | Unset = UNSET
    tx_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rx_bytes = self.rx_bytes

        tx_bytes = self.tx_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rx_bytes is not UNSET:
            field_dict["rxBytes"] = rx_bytes
        if tx_bytes is not UNSET:
            field_dict["txBytes"] = tx_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rx_bytes = d.pop("rxBytes", UNSET)

        tx_bytes = d.pop("txBytes", UNSET)

        vpn_device_month = cls(
            rx_bytes=rx_bytes,
            tx_bytes=tx_bytes,
        )

        vpn_device_month.additional_properties = d
        return vpn_device_month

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
