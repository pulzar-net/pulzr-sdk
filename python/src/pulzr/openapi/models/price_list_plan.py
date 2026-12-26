from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.price_list_plan_included import PriceListPlanIncluded
    from ..models.price_list_plan_limits import PriceListPlanLimits
    from ..models.price_list_plan_rates import PriceListPlanRates


T = TypeVar("T", bound="PriceListPlan")


@_attrs_define
class PriceListPlan:
    """A self-serve plan. Money is a decimal string.

    Attributes:
        name (str | Unset):
        description (str | Unset):
        currency (str | Unset):
        monthly_base (str | Unset):
        included (PriceListPlanIncluded | Unset):
        rates (PriceListPlanRates | Unset):
        limits (PriceListPlanLimits | Unset):
        free (bool | Unset):
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    currency: str | Unset = UNSET
    monthly_base: str | Unset = UNSET
    included: PriceListPlanIncluded | Unset = UNSET
    rates: PriceListPlanRates | Unset = UNSET
    limits: PriceListPlanLimits | Unset = UNSET
    free: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        currency = self.currency

        monthly_base = self.monthly_base

        included: dict[str, Any] | Unset = UNSET
        if not isinstance(self.included, Unset):
            included = self.included.to_dict()

        rates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rates, Unset):
            rates = self.rates.to_dict()

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        free = self.free

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if currency is not UNSET:
            field_dict["currency"] = currency
        if monthly_base is not UNSET:
            field_dict["monthlyBase"] = monthly_base
        if included is not UNSET:
            field_dict["included"] = included
        if rates is not UNSET:
            field_dict["rates"] = rates
        if limits is not UNSET:
            field_dict["limits"] = limits
        if free is not UNSET:
            field_dict["free"] = free

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.price_list_plan_included import PriceListPlanIncluded  # noqa: PLC0415
        from ..models.price_list_plan_limits import PriceListPlanLimits  # noqa: PLC0415
        from ..models.price_list_plan_rates import PriceListPlanRates  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        currency = d.pop("currency", UNSET)

        monthly_base = d.pop("monthlyBase", UNSET)

        _included = d.pop("included", UNSET)
        included: PriceListPlanIncluded | Unset
        if isinstance(_included, Unset):
            included = UNSET
        else:
            included = PriceListPlanIncluded.from_dict(_included)

        _rates = d.pop("rates", UNSET)
        rates: PriceListPlanRates | Unset
        if isinstance(_rates, Unset):
            rates = UNSET
        else:
            rates = PriceListPlanRates.from_dict(_rates)

        _limits = d.pop("limits", UNSET)
        limits: PriceListPlanLimits | Unset
        if isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = PriceListPlanLimits.from_dict(_limits)

        free = d.pop("free", UNSET)

        price_list_plan = cls(
            name=name,
            description=description,
            currency=currency,
            monthly_base=monthly_base,
            included=included,
            rates=rates,
            limits=limits,
            free=free,
        )

        price_list_plan.additional_properties = d
        return price_list_plan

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
