from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.statement_line import StatementLine
    from ..models.statement_org import StatementOrg
    from ..models.statement_period import StatementPeriod
    from ..models.statement_plan import StatementPlan
    from ..models.statement_sub_org import StatementSubOrg
    from ..models.statement_usage import StatementUsage


T = TypeVar("T", bound="Statement")


@_attrs_define
class Statement:
    """
    Attributes:
        org (StatementOrg):
        period (StatementPeriod):
        plan (StatementPlan):
        usage (StatementUsage):
        lines (list[StatementLine]):
        total (str):
        currency (str):
        sub_orgs (list[StatementSubOrg] | Unset): A parent's statement, for its admins. Each sub-org's own usage and
            what it was charged on its own plan.
        grand_total (str | Unset): A parent's statement. Its own total and its sub-orgs' added up, to read; each
            organization pays its own.
    """

    org: StatementOrg
    period: StatementPeriod
    plan: StatementPlan
    usage: StatementUsage
    lines: list[StatementLine]
    total: str
    currency: str
    sub_orgs: list[StatementSubOrg] | Unset = UNSET
    grand_total: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        org = self.org.to_dict()

        period = self.period.to_dict()

        plan = self.plan.to_dict()

        usage = self.usage.to_dict()

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        total = self.total

        currency = self.currency

        sub_orgs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sub_orgs, Unset):
            sub_orgs = []
            for sub_orgs_item_data in self.sub_orgs:
                sub_orgs_item = sub_orgs_item_data.to_dict()
                sub_orgs.append(sub_orgs_item)

        grand_total = self.grand_total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "org": org,
                "period": period,
                "plan": plan,
                "usage": usage,
                "lines": lines,
                "total": total,
                "currency": currency,
            }
        )
        if sub_orgs is not UNSET:
            field_dict["subOrgs"] = sub_orgs
        if grand_total is not UNSET:
            field_dict["grandTotal"] = grand_total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.statement_line import StatementLine  # noqa: PLC0415
        from ..models.statement_org import StatementOrg  # noqa: PLC0415
        from ..models.statement_period import StatementPeriod  # noqa: PLC0415
        from ..models.statement_plan import StatementPlan  # noqa: PLC0415
        from ..models.statement_sub_org import StatementSubOrg  # noqa: PLC0415
        from ..models.statement_usage import StatementUsage  # noqa: PLC0415

        d = dict(src_dict)
        org = StatementOrg.from_dict(d.pop("org"))

        period = StatementPeriod.from_dict(d.pop("period"))

        plan = StatementPlan.from_dict(d.pop("plan"))

        usage = StatementUsage.from_dict(d.pop("usage"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = StatementLine.from_dict(lines_item_data)

            lines.append(lines_item)

        total = d.pop("total")

        currency = d.pop("currency")

        _sub_orgs = d.pop("subOrgs", UNSET)
        sub_orgs: list[StatementSubOrg] | Unset = UNSET
        if _sub_orgs is not UNSET:
            sub_orgs = []
            for sub_orgs_item_data in _sub_orgs:
                sub_orgs_item = StatementSubOrg.from_dict(sub_orgs_item_data)

                sub_orgs.append(sub_orgs_item)

        grand_total = d.pop("grandTotal", UNSET)

        statement = cls(
            org=org,
            period=period,
            plan=plan,
            usage=usage,
            lines=lines,
            total=total,
            currency=currency,
            sub_orgs=sub_orgs,
            grand_total=grand_total,
        )

        statement.additional_properties = d
        return statement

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
