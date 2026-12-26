from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UsageValueCostLine")


@_attrs_define
class UsageValueCostLine:
    """
    Attributes:
        item (str): sim.lines, sim.data, ai.agents, ai.calls or storage.
        label (str):
        detail (str):
        quantity (str):
        unit (str):
        amount (None | str): USD. Null when there is no rate; the line is then not in the total.
        vendor (None | str | Unset):
        unit_rate (None | str | Unset):
    """

    item: str
    label: str
    detail: str
    quantity: str
    unit: str
    amount: None | str
    vendor: None | str | Unset = UNSET
    unit_rate: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item = self.item

        label = self.label

        detail = self.detail

        quantity = self.quantity

        unit = self.unit

        amount: None | str
        amount = self.amount

        vendor: None | str | Unset
        if isinstance(self.vendor, Unset):
            vendor = UNSET
        else:
            vendor = self.vendor

        unit_rate: None | str | Unset
        if isinstance(self.unit_rate, Unset):
            unit_rate = UNSET
        else:
            unit_rate = self.unit_rate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "item": item,
                "label": label,
                "detail": detail,
                "quantity": quantity,
                "unit": unit,
                "amount": amount,
            }
        )
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if unit_rate is not UNSET:
            field_dict["unitRate"] = unit_rate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        item = d.pop("item")

        label = d.pop("label")

        detail = d.pop("detail")

        quantity = d.pop("quantity")

        unit = d.pop("unit")

        def _parse_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        amount = _parse_amount(d.pop("amount"))

        def _parse_vendor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vendor = _parse_vendor(d.pop("vendor", UNSET))

        def _parse_unit_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_rate = _parse_unit_rate(d.pop("unitRate", UNSET))

        usage_value_cost_line = cls(
            item=item,
            label=label,
            detail=detail,
            quantity=quantity,
            unit=unit,
            amount=amount,
            vendor=vendor,
            unit_rate=unit_rate,
        )

        usage_value_cost_line.additional_properties = d
        return usage_value_cost_line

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
