from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_metric import GatewayMetric


T = TypeVar("T", bound="GetGatewayBleMetricsResponse")


@_attrs_define
class GetGatewayBleMetricsResponse:
    """
    Attributes:
        adverts (GatewayMetric | Unset):
        beacons (GatewayMetric | Unset):
        rssi (GatewayMetric | Unset):
    """

    adverts: GatewayMetric | Unset = UNSET
    beacons: GatewayMetric | Unset = UNSET
    rssi: GatewayMetric | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        adverts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.adverts, Unset):
            adverts = self.adverts.to_dict()

        beacons: dict[str, Any] | Unset = UNSET
        if not isinstance(self.beacons, Unset):
            beacons = self.beacons.to_dict()

        rssi: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rssi, Unset):
            rssi = self.rssi.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if adverts is not UNSET:
            field_dict["adverts"] = adverts
        if beacons is not UNSET:
            field_dict["beacons"] = beacons
        if rssi is not UNSET:
            field_dict["rssi"] = rssi

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_metric import GatewayMetric  # noqa: PLC0415

        d = dict(src_dict)
        _adverts = d.pop("adverts", UNSET)
        adverts: GatewayMetric | Unset
        if isinstance(_adverts, Unset):
            adverts = UNSET
        else:
            adverts = GatewayMetric.from_dict(_adverts)

        _beacons = d.pop("beacons", UNSET)
        beacons: GatewayMetric | Unset
        if isinstance(_beacons, Unset):
            beacons = UNSET
        else:
            beacons = GatewayMetric.from_dict(_beacons)

        _rssi = d.pop("rssi", UNSET)
        rssi: GatewayMetric | Unset
        if isinstance(_rssi, Unset):
            rssi = UNSET
        else:
            rssi = GatewayMetric.from_dict(_rssi)

        get_gateway_ble_metrics_response = cls(
            adverts=adverts,
            beacons=beacons,
            rssi=rssi,
        )

        get_gateway_ble_metrics_response.additional_properties = d
        return get_gateway_ble_metrics_response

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
