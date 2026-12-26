from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.statement_line import StatementLine


T = TypeVar("T", bound="UsageValueListValue")


@_attrs_define
class UsageValueListValue:
    """
    Attributes:
        plan (str | Unset):
        total (str | Unset):
        currency (str | Unset):
        lines (list[StatementLine] | Unset):
    """

    plan: str | Unset = UNSET
    total: str | Unset = UNSET
    currency: str | Unset = UNSET
    lines: list[StatementLine] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plan = self.plan

        total = self.total

        currency = self.currency

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if plan is not UNSET:
            field_dict["plan"] = plan
        if total is not UNSET:
            field_dict["total"] = total
        if currency is not UNSET:
            field_dict["currency"] = currency
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.statement_line import StatementLine  # noqa: PLC0415

        d = dict(src_dict)
        plan = d.pop("plan", UNSET)

        total = d.pop("total", UNSET)

        currency = d.pop("currency", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[StatementLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = StatementLine.from_dict(lines_item_data)

                lines.append(lines_item)

        usage_value_list_value = cls(
            plan=plan,
            total=total,
            currency=currency,
            lines=lines,
        )

        usage_value_list_value.additional_properties = d
        return usage_value_list_value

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
