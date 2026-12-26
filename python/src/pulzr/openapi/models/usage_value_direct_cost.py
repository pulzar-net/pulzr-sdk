from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_value_cost_line import UsageValueCostLine
    from ..models.usage_value_direct_cost_ai_by_user_item import (
        UsageValueDirectCostAiByUserItem,
    )
    from ..models.usage_value_direct_cost_excluded_item import (
        UsageValueDirectCostExcludedItem,
    )


T = TypeVar("T", bound="UsageValueDirectCost")


@_attrs_define
class UsageValueDirectCost:
    """
    Attributes:
        total (str | Unset):
        currency (str | Unset):
        lines (list[UsageValueCostLine] | Unset):
        excluded (list[UsageValueDirectCostExcludedItem] | Unset):
        ai_by_user (list[UsageValueDirectCostAiByUserItem] | Unset):
    """

    total: str | Unset = UNSET
    currency: str | Unset = UNSET
    lines: list[UsageValueCostLine] | Unset = UNSET
    excluded: list[UsageValueDirectCostExcludedItem] | Unset = UNSET
    ai_by_user: list[UsageValueDirectCostAiByUserItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total = self.total

        currency = self.currency

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        excluded: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.excluded, Unset):
            excluded = []
            for excluded_item_data in self.excluded:
                excluded_item = excluded_item_data.to_dict()
                excluded.append(excluded_item)

        ai_by_user: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ai_by_user, Unset):
            ai_by_user = []
            for ai_by_user_item_data in self.ai_by_user:
                ai_by_user_item = ai_by_user_item_data.to_dict()
                ai_by_user.append(ai_by_user_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if total is not UNSET:
            field_dict["total"] = total
        if currency is not UNSET:
            field_dict["currency"] = currency
        if lines is not UNSET:
            field_dict["lines"] = lines
        if excluded is not UNSET:
            field_dict["excluded"] = excluded
        if ai_by_user is not UNSET:
            field_dict["aiByUser"] = ai_by_user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_value_cost_line import UsageValueCostLine  # noqa: PLC0415
        from ..models.usage_value_direct_cost_ai_by_user_item import (
            UsageValueDirectCostAiByUserItem,  # noqa: PLC0415
        )
        from ..models.usage_value_direct_cost_excluded_item import (
            UsageValueDirectCostExcludedItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        total = d.pop("total", UNSET)

        currency = d.pop("currency", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[UsageValueCostLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = UsageValueCostLine.from_dict(lines_item_data)

                lines.append(lines_item)

        _excluded = d.pop("excluded", UNSET)
        excluded: list[UsageValueDirectCostExcludedItem] | Unset = UNSET
        if _excluded is not UNSET:
            excluded = []
            for excluded_item_data in _excluded:
                excluded_item = UsageValueDirectCostExcludedItem.from_dict(
                    excluded_item_data
                )

                excluded.append(excluded_item)

        _ai_by_user = d.pop("aiByUser", UNSET)
        ai_by_user: list[UsageValueDirectCostAiByUserItem] | Unset = UNSET
        if _ai_by_user is not UNSET:
            ai_by_user = []
            for ai_by_user_item_data in _ai_by_user:
                ai_by_user_item = UsageValueDirectCostAiByUserItem.from_dict(
                    ai_by_user_item_data
                )

                ai_by_user.append(ai_by_user_item)

        usage_value_direct_cost = cls(
            total=total,
            currency=currency,
            lines=lines,
            excluded=excluded,
            ai_by_user=ai_by_user,
        )

        usage_value_direct_cost.additional_properties = d
        return usage_value_direct_cost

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
