from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingGatewayLine")


@_attrs_define
class PricingGatewayLine:
    """
    Attributes:
        model (str | Unset):
        environment (str | Unset):
        name (str | Unset):
        count (int | Unset):
        unit_price (str | Unset):
        setup_fee (str | Unset):
        subtotal (str | Unset): Count times unit price plus setup fee.
    """

    model: str | Unset = UNSET
    environment: str | Unset = UNSET
    name: str | Unset = UNSET
    count: int | Unset = UNSET
    unit_price: str | Unset = UNSET
    setup_fee: str | Unset = UNSET
    subtotal: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        environment = self.environment

        name = self.name

        count = self.count

        unit_price = self.unit_price

        setup_fee = self.setup_fee

        subtotal = self.subtotal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if model is not UNSET:
            field_dict["model"] = model
        if environment is not UNSET:
            field_dict["environment"] = environment
        if name is not UNSET:
            field_dict["name"] = name
        if count is not UNSET:
            field_dict["count"] = count
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if setup_fee is not UNSET:
            field_dict["setupFee"] = setup_fee
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        model = d.pop("model", UNSET)

        environment = d.pop("environment", UNSET)

        name = d.pop("name", UNSET)

        count = d.pop("count", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        setup_fee = d.pop("setupFee", UNSET)

        subtotal = d.pop("subtotal", UNSET)

        pricing_gateway_line = cls(
            model=model,
            environment=environment,
            name=name,
            count=count,
            unit_price=unit_price,
            setup_fee=setup_fee,
            subtotal=subtotal,
        )

        pricing_gateway_line.additional_properties = d
        return pricing_gateway_line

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
