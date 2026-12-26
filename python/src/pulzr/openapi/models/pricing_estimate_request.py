from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_estimate_request_site import PricingEstimateRequestSite


T = TypeVar("T", bound="PricingEstimateRequest")


@_attrs_define
class PricingEstimateRequest:
    """
    Attributes:
        sites (list[PricingEstimateRequestSite]):
        retention_days (int | Unset): History wanted. Picks the smallest plan that keeps it that long.
        uplinks_per_device_per_day (int | Unset): Assumed reporting rate; the default is a reading every three minutes.
        payload_bytes (int | Unset): Assumed payload size.
    """

    sites: list[PricingEstimateRequestSite]
    retention_days: int | Unset = UNSET
    uplinks_per_device_per_day: int | Unset = UNSET
    payload_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sites = []
        for sites_item_data in self.sites:
            sites_item = sites_item_data.to_dict()
            sites.append(sites_item)

        retention_days = self.retention_days

        uplinks_per_device_per_day = self.uplinks_per_device_per_day

        payload_bytes = self.payload_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sites": sites,
            }
        )
        if retention_days is not UNSET:
            field_dict["retentionDays"] = retention_days
        if uplinks_per_device_per_day is not UNSET:
            field_dict["uplinksPerDevicePerDay"] = uplinks_per_device_per_day
        if payload_bytes is not UNSET:
            field_dict["payloadBytes"] = payload_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_estimate_request_site import PricingEstimateRequestSite  # noqa: PLC0415

        d = dict(src_dict)
        sites = []
        _sites = d.pop("sites")
        for sites_item_data in _sites:
            sites_item = PricingEstimateRequestSite.from_dict(sites_item_data)

            sites.append(sites_item)

        retention_days = d.pop("retentionDays", UNSET)

        uplinks_per_device_per_day = d.pop("uplinksPerDevicePerDay", UNSET)

        payload_bytes = d.pop("payloadBytes", UNSET)

        pricing_estimate_request = cls(
            sites=sites,
            retention_days=retention_days,
            uplinks_per_device_per_day=uplinks_per_device_per_day,
            payload_bytes=payload_bytes,
        )

        pricing_estimate_request.additional_properties = d
        return pricing_estimate_request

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
