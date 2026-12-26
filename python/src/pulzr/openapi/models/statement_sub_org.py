from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.statement_sub_org_org import StatementSubOrgOrg
    from ..models.statement_sub_org_usage import StatementSubOrgUsage


T = TypeVar("T", bound="StatementSubOrg")


@_attrs_define
class StatementSubOrg:
    """
    Attributes:
        org (StatementSubOrgOrg | Unset):
        plan (str | Unset):
        usage (StatementSubOrgUsage | Unset):
        total (str | Unset):
        currency (str | Unset):
    """

    org: StatementSubOrgOrg | Unset = UNSET
    plan: str | Unset = UNSET
    usage: StatementSubOrgUsage | Unset = UNSET
    total: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        org: dict[str, Any] | Unset = UNSET
        if not isinstance(self.org, Unset):
            org = self.org.to_dict()

        plan = self.plan

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        total = self.total

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if org is not UNSET:
            field_dict["org"] = org
        if plan is not UNSET:
            field_dict["plan"] = plan
        if usage is not UNSET:
            field_dict["usage"] = usage
        if total is not UNSET:
            field_dict["total"] = total
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.statement_sub_org_org import StatementSubOrgOrg  # noqa: PLC0415
        from ..models.statement_sub_org_usage import StatementSubOrgUsage  # noqa: PLC0415

        d = dict(src_dict)
        _org = d.pop("org", UNSET)
        org: StatementSubOrgOrg | Unset
        if isinstance(_org, Unset):
            org = UNSET
        else:
            org = StatementSubOrgOrg.from_dict(_org)

        plan = d.pop("plan", UNSET)

        _usage = d.pop("usage", UNSET)
        usage: StatementSubOrgUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = StatementSubOrgUsage.from_dict(_usage)

        total = d.pop("total", UNSET)

        currency = d.pop("currency", UNSET)

        statement_sub_org = cls(
            org=org,
            plan=plan,
            usage=usage,
            total=total,
            currency=currency,
        )

        statement_sub_org.additional_properties = d
        return statement_sub_org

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
