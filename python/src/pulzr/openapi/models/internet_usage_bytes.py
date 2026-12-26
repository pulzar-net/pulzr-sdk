from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="InternetUsageBytes")


@_attrs_define
class InternetUsageBytes:
    """
    Attributes:
        tx_bytes (int): Sent by the client.
        rx_bytes (int): Received by the client.
    """

    tx_bytes: int
    rx_bytes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_bytes = self.tx_bytes

        rx_bytes = self.rx_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "txBytes": tx_bytes,
                "rxBytes": rx_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_bytes = d.pop("txBytes")

        rx_bytes = d.pop("rxBytes")

        internet_usage_bytes = cls(
            tx_bytes=tx_bytes,
            rx_bytes=rx_bytes,
        )

        internet_usage_bytes.additional_properties = d
        return internet_usage_bytes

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
