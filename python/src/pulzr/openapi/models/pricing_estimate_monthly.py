from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_estimate_monthly_assumptions import (
        PricingEstimateMonthlyAssumptions,
    )
    from ..models.pricing_estimate_monthly_lines_item import (
        PricingEstimateMonthlyLinesItem,
    )


T = TypeVar("T", bound="PricingEstimateMonthly")


@_attrs_define
class PricingEstimateMonthly:
    """
    Attributes:
        lines (list[PricingEstimateMonthlyLinesItem] | Unset):
        total (str | Unset):
        currency (str | Unset):
        assumptions (PricingEstimateMonthlyAssumptions | Unset):
    """

    lines: list[PricingEstimateMonthlyLinesItem] | Unset = UNSET
    total: str | Unset = UNSET
    currency: str | Unset = UNSET
    assumptions: PricingEstimateMonthlyAssumptions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        total = self.total

        currency = self.currency

        assumptions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.assumptions, Unset):
            assumptions = self.assumptions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if lines is not UNSET:
            field_dict["lines"] = lines
        if total is not UNSET:
            field_dict["total"] = total
        if currency is not UNSET:
            field_dict["currency"] = currency
        if assumptions is not UNSET:
            field_dict["assumptions"] = assumptions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_estimate_monthly_assumptions import (
            PricingEstimateMonthlyAssumptions,  # noqa: PLC0415
        )
        from ..models.pricing_estimate_monthly_lines_item import (
            PricingEstimateMonthlyLinesItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _lines = d.pop("lines", UNSET)
        lines: list[PricingEstimateMonthlyLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = PricingEstimateMonthlyLinesItem.from_dict(lines_item_data)

                lines.append(lines_item)

        total = d.pop("total", UNSET)

        currency = d.pop("currency", UNSET)

        _assumptions = d.pop("assumptions", UNSET)
        assumptions: PricingEstimateMonthlyAssumptions | Unset
        if isinstance(_assumptions, Unset):
            assumptions = UNSET
        else:
            assumptions = PricingEstimateMonthlyAssumptions.from_dict(_assumptions)

        pricing_estimate_monthly = cls(
            lines=lines,
            total=total,
            currency=currency,
            assumptions=assumptions,
        )

        pricing_estimate_monthly.additional_properties = d
        return pricing_estimate_monthly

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
