from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="StatementLine")


@_attrs_define
class StatementLine:
    """
    Attributes:
        label (str):
        detail (str):
        quantity (str):
        unit_rate (str):
        amount (str):
    """

    label: str
    detail: str
    quantity: str
    unit_rate: str
    amount: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        detail = self.detail

        quantity = self.quantity

        unit_rate = self.unit_rate

        amount = self.amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "label": label,
                "detail": detail,
                "quantity": quantity,
                "unitRate": unit_rate,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label = d.pop("label")

        detail = d.pop("detail")

        quantity = d.pop("quantity")

        unit_rate = d.pop("unitRate")

        amount = d.pop("amount")

        statement_line = cls(
            label=label,
            detail=detail,
            quantity=quantity,
            unit_rate=unit_rate,
            amount=amount,
        )

        statement_line.additional_properties = d
        return statement_line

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
