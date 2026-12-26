from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingEstimateSims")


@_attrs_define
class PricingEstimateSims:
    """
    Attributes:
        count (int | Unset):
        unit_price (None | str | Unset):
        included_mb_each (int | None | Unset): Data each SIM includes. Overage is not estimated.
    """

    count: int | Unset = UNSET
    unit_price: None | str | Unset = UNSET
    included_mb_each: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        unit_price: None | str | Unset
        if isinstance(self.unit_price, Unset):
            unit_price = UNSET
        else:
            unit_price = self.unit_price

        included_mb_each: int | None | Unset
        if isinstance(self.included_mb_each, Unset):
            included_mb_each = UNSET
        else:
            included_mb_each = self.included_mb_each

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if included_mb_each is not UNSET:
            field_dict["includedMbEach"] = included_mb_each

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count", UNSET)

        def _parse_unit_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_price = _parse_unit_price(d.pop("unitPrice", UNSET))

        def _parse_included_mb_each(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        included_mb_each = _parse_included_mb_each(d.pop("includedMbEach", UNSET))

        pricing_estimate_sims = cls(
            count=count,
            unit_price=unit_price,
            included_mb_each=included_mb_each,
        )

        pricing_estimate_sims.additional_properties = d
        return pricing_estimate_sims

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
