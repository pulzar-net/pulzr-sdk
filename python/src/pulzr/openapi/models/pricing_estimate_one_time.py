from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingEstimateOneTime")


@_attrs_define
class PricingEstimateOneTime:
    """Gateways with their setup fees, SIM fees, and the total.

    Attributes:
        hardware (str | Unset):
        sims (str | Unset):
        total (str | Unset):
        currency (str | Unset):
    """

    hardware: str | Unset = UNSET
    sims: str | Unset = UNSET
    total: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hardware = self.hardware

        sims = self.sims

        total = self.total

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hardware is not UNSET:
            field_dict["hardware"] = hardware
        if sims is not UNSET:
            field_dict["sims"] = sims
        if total is not UNSET:
            field_dict["total"] = total
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hardware = d.pop("hardware", UNSET)

        sims = d.pop("sims", UNSET)

        total = d.pop("total", UNSET)

        currency = d.pop("currency", UNSET)

        pricing_estimate_one_time = cls(
            hardware=hardware,
            sims=sims,
            total=total,
            currency=currency,
        )

        pricing_estimate_one_time.additional_properties = d
        return pricing_estimate_one_time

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
