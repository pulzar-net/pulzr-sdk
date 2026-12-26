from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.usage_value_charged import UsageValueCharged
    from ..models.usage_value_direct_cost import UsageValueDirectCost
    from ..models.usage_value_list_value import UsageValueListValue
    from ..models.usage_value_usage import UsageValueUsage


T = TypeVar("T", bound="UsageValue")


@_attrs_define
class UsageValue:
    """
    Attributes:
        alias (str):
        name (str):
        plan (str):
        charged (UsageValueCharged):
        list_value (UsageValueListValue):
        direct_cost (UsageValueDirectCost):
        usage (UsageValueUsage | Unset):
    """

    alias: str
    name: str
    plan: str
    charged: UsageValueCharged
    list_value: UsageValueListValue
    direct_cost: UsageValueDirectCost
    usage: UsageValueUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias = self.alias

        name = self.name

        plan = self.plan

        charged = self.charged.to_dict()

        list_value = self.list_value.to_dict()

        direct_cost = self.direct_cost.to_dict()

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alias": alias,
                "name": name,
                "plan": plan,
                "charged": charged,
                "listValue": list_value,
                "directCost": direct_cost,
            }
        )
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_value_charged import UsageValueCharged  # noqa: PLC0415
        from ..models.usage_value_direct_cost import UsageValueDirectCost  # noqa: PLC0415
        from ..models.usage_value_list_value import UsageValueListValue  # noqa: PLC0415
        from ..models.usage_value_usage import UsageValueUsage  # noqa: PLC0415

        d = dict(src_dict)
        alias = d.pop("alias")

        name = d.pop("name")

        plan = d.pop("plan")

        charged = UsageValueCharged.from_dict(d.pop("charged"))

        list_value = UsageValueListValue.from_dict(d.pop("listValue"))

        direct_cost = UsageValueDirectCost.from_dict(d.pop("directCost"))

        _usage = d.pop("usage", UNSET)
        usage: UsageValueUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = UsageValueUsage.from_dict(_usage)

        usage_value = cls(
            alias=alias,
            name=name,
            plan=plan,
            charged=charged,
            list_value=list_value,
            direct_cost=direct_cost,
            usage=usage,
        )

        usage_value.additional_properties = d
        return usage_value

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
