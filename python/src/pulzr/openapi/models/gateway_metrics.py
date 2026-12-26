from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_metric import GatewayMetric


T = TypeVar("T", bound="GatewayMetrics")


@_attrs_define
class GatewayMetrics:
    """
    Attributes:
        rx_packets (GatewayMetric | Unset):
        tx_packets (GatewayMetric | Unset):
        rx_packets_per_freq (GatewayMetric | Unset):
        rx_packets_per_dr (GatewayMetric | Unset):
        tx_packets_per_freq (GatewayMetric | Unset):
        tx_packets_per_dr (GatewayMetric | Unset):
        tx_packets_per_status (GatewayMetric | Unset):
    """

    rx_packets: GatewayMetric | Unset = UNSET
    tx_packets: GatewayMetric | Unset = UNSET
    rx_packets_per_freq: GatewayMetric | Unset = UNSET
    rx_packets_per_dr: GatewayMetric | Unset = UNSET
    tx_packets_per_freq: GatewayMetric | Unset = UNSET
    tx_packets_per_dr: GatewayMetric | Unset = UNSET
    tx_packets_per_status: GatewayMetric | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rx_packets: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rx_packets, Unset):
            rx_packets = self.rx_packets.to_dict()

        tx_packets: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tx_packets, Unset):
            tx_packets = self.tx_packets.to_dict()

        rx_packets_per_freq: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rx_packets_per_freq, Unset):
            rx_packets_per_freq = self.rx_packets_per_freq.to_dict()

        rx_packets_per_dr: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rx_packets_per_dr, Unset):
            rx_packets_per_dr = self.rx_packets_per_dr.to_dict()

        tx_packets_per_freq: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tx_packets_per_freq, Unset):
            tx_packets_per_freq = self.tx_packets_per_freq.to_dict()

        tx_packets_per_dr: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tx_packets_per_dr, Unset):
            tx_packets_per_dr = self.tx_packets_per_dr.to_dict()

        tx_packets_per_status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tx_packets_per_status, Unset):
            tx_packets_per_status = self.tx_packets_per_status.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rx_packets is not UNSET:
            field_dict["rxPackets"] = rx_packets
        if tx_packets is not UNSET:
            field_dict["txPackets"] = tx_packets
        if rx_packets_per_freq is not UNSET:
            field_dict["rxPacketsPerFreq"] = rx_packets_per_freq
        if rx_packets_per_dr is not UNSET:
            field_dict["rxPacketsPerDr"] = rx_packets_per_dr
        if tx_packets_per_freq is not UNSET:
            field_dict["txPacketsPerFreq"] = tx_packets_per_freq
        if tx_packets_per_dr is not UNSET:
            field_dict["txPacketsPerDr"] = tx_packets_per_dr
        if tx_packets_per_status is not UNSET:
            field_dict["txPacketsPerStatus"] = tx_packets_per_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_metric import GatewayMetric  # noqa: PLC0415

        d = dict(src_dict)
        _rx_packets = d.pop("rxPackets", UNSET)
        rx_packets: GatewayMetric | Unset
        if isinstance(_rx_packets, Unset):
            rx_packets = UNSET
        else:
            rx_packets = GatewayMetric.from_dict(_rx_packets)

        _tx_packets = d.pop("txPackets", UNSET)
        tx_packets: GatewayMetric | Unset
        if isinstance(_tx_packets, Unset):
            tx_packets = UNSET
        else:
            tx_packets = GatewayMetric.from_dict(_tx_packets)

        _rx_packets_per_freq = d.pop("rxPacketsPerFreq", UNSET)
        rx_packets_per_freq: GatewayMetric | Unset
        if isinstance(_rx_packets_per_freq, Unset):
            rx_packets_per_freq = UNSET
        else:
            rx_packets_per_freq = GatewayMetric.from_dict(_rx_packets_per_freq)

        _rx_packets_per_dr = d.pop("rxPacketsPerDr", UNSET)
        rx_packets_per_dr: GatewayMetric | Unset
        if isinstance(_rx_packets_per_dr, Unset):
            rx_packets_per_dr = UNSET
        else:
            rx_packets_per_dr = GatewayMetric.from_dict(_rx_packets_per_dr)

        _tx_packets_per_freq = d.pop("txPacketsPerFreq", UNSET)
        tx_packets_per_freq: GatewayMetric | Unset
        if isinstance(_tx_packets_per_freq, Unset):
            tx_packets_per_freq = UNSET
        else:
            tx_packets_per_freq = GatewayMetric.from_dict(_tx_packets_per_freq)

        _tx_packets_per_dr = d.pop("txPacketsPerDr", UNSET)
        tx_packets_per_dr: GatewayMetric | Unset
        if isinstance(_tx_packets_per_dr, Unset):
            tx_packets_per_dr = UNSET
        else:
            tx_packets_per_dr = GatewayMetric.from_dict(_tx_packets_per_dr)

        _tx_packets_per_status = d.pop("txPacketsPerStatus", UNSET)
        tx_packets_per_status: GatewayMetric | Unset
        if isinstance(_tx_packets_per_status, Unset):
            tx_packets_per_status = UNSET
        else:
            tx_packets_per_status = GatewayMetric.from_dict(_tx_packets_per_status)

        gateway_metrics = cls(
            rx_packets=rx_packets,
            tx_packets=tx_packets,
            rx_packets_per_freq=rx_packets_per_freq,
            rx_packets_per_dr=rx_packets_per_dr,
            tx_packets_per_freq=tx_packets_per_freq,
            tx_packets_per_dr=tx_packets_per_dr,
            tx_packets_per_status=tx_packets_per_status,
        )

        gateway_metrics.additional_properties = d
        return gateway_metrics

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
