from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PriceListHardwareSim")


@_attrs_define
class PriceListHardwareSim:
    """
    Attributes:
        fee (None | str | Unset):
        included_mb (int | None | Unset):
        cents_per_mb (int | None | Unset):
    """

    fee: None | str | Unset = UNSET
    included_mb: int | None | Unset = UNSET
    cents_per_mb: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fee: None | str | Unset
        if isinstance(self.fee, Unset):
            fee = UNSET
        else:
            fee = self.fee

        included_mb: int | None | Unset
        if isinstance(self.included_mb, Unset):
            included_mb = UNSET
        else:
            included_mb = self.included_mb

        cents_per_mb: int | None | Unset
        if isinstance(self.cents_per_mb, Unset):
            cents_per_mb = UNSET
        else:
            cents_per_mb = self.cents_per_mb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fee is not UNSET:
            field_dict["fee"] = fee
        if included_mb is not UNSET:
            field_dict["includedMb"] = included_mb
        if cents_per_mb is not UNSET:
            field_dict["centsPerMb"] = cents_per_mb

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_fee(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fee = _parse_fee(d.pop("fee", UNSET))

        def _parse_included_mb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        included_mb = _parse_included_mb(d.pop("includedMb", UNSET))

        def _parse_cents_per_mb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cents_per_mb = _parse_cents_per_mb(d.pop("centsPerMb", UNSET))

        price_list_hardware_sim = cls(
            fee=fee,
            included_mb=included_mb,
            cents_per_mb=cents_per_mb,
        )

        price_list_hardware_sim.additional_properties = d
        return price_list_hardware_sim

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
