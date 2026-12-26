from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VpnDataAllowance")


@_attrs_define
class VpnDataAllowance:
    """Decimal strings. `includedGb` null is a plan with no VPN data allowance.

    Attributes:
        included_gb (None | str | Unset):
        used_gb (str | Unset):
        over_gb (str | Unset):
        rate (None | str | Unset): Per GB past the allowance.
        amount (None | str | Unset): The overage, computed and not charged.
        percent (int | None | Unset):
    """

    included_gb: None | str | Unset = UNSET
    used_gb: str | Unset = UNSET
    over_gb: str | Unset = UNSET
    rate: None | str | Unset = UNSET
    amount: None | str | Unset = UNSET
    percent: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        included_gb: None | str | Unset
        if isinstance(self.included_gb, Unset):
            included_gb = UNSET
        else:
            included_gb = self.included_gb

        used_gb = self.used_gb

        over_gb = self.over_gb

        rate: None | str | Unset
        if isinstance(self.rate, Unset):
            rate = UNSET
        else:
            rate = self.rate

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        percent: int | None | Unset
        if isinstance(self.percent, Unset):
            percent = UNSET
        else:
            percent = self.percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if included_gb is not UNSET:
            field_dict["includedGb"] = included_gb
        if used_gb is not UNSET:
            field_dict["usedGb"] = used_gb
        if over_gb is not UNSET:
            field_dict["overGb"] = over_gb
        if rate is not UNSET:
            field_dict["rate"] = rate
        if amount is not UNSET:
            field_dict["amount"] = amount
        if percent is not UNSET:
            field_dict["percent"] = percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_included_gb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        included_gb = _parse_included_gb(d.pop("includedGb", UNSET))

        used_gb = d.pop("usedGb", UNSET)

        over_gb = d.pop("overGb", UNSET)

        def _parse_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate = _parse_rate(d.pop("rate", UNSET))

        def _parse_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        percent = _parse_percent(d.pop("percent", UNSET))

        vpn_data_allowance = cls(
            included_gb=included_gb,
            used_gb=used_gb,
            over_gb=over_gb,
            rate=rate,
            amount=amount,
            percent=percent,
        )

        vpn_data_allowance.additional_properties = d
        return vpn_data_allowance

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
