from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.plan_included import PlanIncluded
    from ..models.plan_rates import PlanRates


T = TypeVar("T", bound="Plan")


@_attrs_define
class Plan:
    """A plan's current rate card. Money is a decimal string.

    Attributes:
        name (str):
        description (None | str):
        currency (str):
        monthly_base (str):
        included (PlanIncluded):
        rates (PlanRates):
        current (bool):
    """

    name: str
    description: None | str
    currency: str
    monthly_base: str
    included: PlanIncluded
    rates: PlanRates
    current: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str
        description = self.description

        currency = self.currency

        monthly_base = self.monthly_base

        included = self.included.to_dict()

        rates = self.rates.to_dict()

        current = self.current

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "description": description,
                "currency": currency,
                "monthlyBase": monthly_base,
                "included": included,
                "rates": rates,
                "current": current,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_included import PlanIncluded  # noqa: PLC0415
        from ..models.plan_rates import PlanRates  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        currency = d.pop("currency")

        monthly_base = d.pop("monthlyBase")

        included = PlanIncluded.from_dict(d.pop("included"))

        rates = PlanRates.from_dict(d.pop("rates"))

        current = d.pop("current")

        plan = cls(
            name=name,
            description=description,
            currency=currency,
            monthly_base=monthly_base,
            included=included,
            rates=rates,
            current=current,
        )

        plan.additional_properties = d
        return plan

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
