from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetStatementQuery")


@_attrs_define
class GetStatementQuery:
    """
    Attributes:
        sub_org (str | Unset): A sub-org's alias, for its parent's admins.
        year (int | Unset): Defaults to the current year.
        month (int | Unset): 1 to 12. Defaults to the current month.
    """

    sub_org: str | Unset = UNSET
    year: int | Unset = UNSET
    month: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sub_org = self.sub_org

        year = self.year

        month = self.month

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sub_org is not UNSET:
            field_dict["subOrg"] = sub_org
        if year is not UNSET:
            field_dict["year"] = year
        if month is not UNSET:
            field_dict["month"] = month

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sub_org = d.pop("subOrg", UNSET)

        year = d.pop("year", UNSET)

        month = d.pop("month", UNSET)

        get_statement_query = cls(
            sub_org=sub_org,
            year=year,
            month=month,
        )

        get_statement_query.additional_properties = d
        return get_statement_query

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
