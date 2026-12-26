from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlanRates")


@_attrs_define
class PlanRates:
    """
    Attributes:
        device_month (str | Unset):
        storage_gb_month (str | Unset):
        per_million_uplinks (str | Unset):
        per_million_agent_tokens (str | Unset):
        sim_month (str | Unset):
    """

    device_month: str | Unset = UNSET
    storage_gb_month: str | Unset = UNSET
    per_million_uplinks: str | Unset = UNSET
    per_million_agent_tokens: str | Unset = UNSET
    sim_month: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_month = self.device_month

        storage_gb_month = self.storage_gb_month

        per_million_uplinks = self.per_million_uplinks

        per_million_agent_tokens = self.per_million_agent_tokens

        sim_month = self.sim_month

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device_month is not UNSET:
            field_dict["deviceMonth"] = device_month
        if storage_gb_month is not UNSET:
            field_dict["storageGbMonth"] = storage_gb_month
        if per_million_uplinks is not UNSET:
            field_dict["perMillionUplinks"] = per_million_uplinks
        if per_million_agent_tokens is not UNSET:
            field_dict["perMillionAgentTokens"] = per_million_agent_tokens
        if sim_month is not UNSET:
            field_dict["simMonth"] = sim_month

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device_month = d.pop("deviceMonth", UNSET)

        storage_gb_month = d.pop("storageGbMonth", UNSET)

        per_million_uplinks = d.pop("perMillionUplinks", UNSET)

        per_million_agent_tokens = d.pop("perMillionAgentTokens", UNSET)

        sim_month = d.pop("simMonth", UNSET)

        plan_rates = cls(
            device_month=device_month,
            storage_gb_month=storage_gb_month,
            per_million_uplinks=per_million_uplinks,
            per_million_agent_tokens=per_million_agent_tokens,
            sim_month=sim_month,
        )

        plan_rates.additional_properties = d
        return plan_rates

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
