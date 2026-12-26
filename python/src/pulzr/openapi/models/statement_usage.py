from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementUsage")


@_attrs_define
class StatementUsage:
    """
    Attributes:
        uplinks (int | Unset):
        peak_devices (int | Unset):
        gb_month (str | Unset):
        peak_gb (str | Unset):
        retention_days (int | Unset):
        sims (int | Unset):
        agent_tokens (int | Unset):
    """

    uplinks: int | Unset = UNSET
    peak_devices: int | Unset = UNSET
    gb_month: str | Unset = UNSET
    peak_gb: str | Unset = UNSET
    retention_days: int | Unset = UNSET
    sims: int | Unset = UNSET
    agent_tokens: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uplinks = self.uplinks

        peak_devices = self.peak_devices

        gb_month = self.gb_month

        peak_gb = self.peak_gb

        retention_days = self.retention_days

        sims = self.sims

        agent_tokens = self.agent_tokens

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uplinks is not UNSET:
            field_dict["uplinks"] = uplinks
        if peak_devices is not UNSET:
            field_dict["peakDevices"] = peak_devices
        if gb_month is not UNSET:
            field_dict["gbMonth"] = gb_month
        if peak_gb is not UNSET:
            field_dict["peakGb"] = peak_gb
        if retention_days is not UNSET:
            field_dict["retentionDays"] = retention_days
        if sims is not UNSET:
            field_dict["sims"] = sims
        if agent_tokens is not UNSET:
            field_dict["agentTokens"] = agent_tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uplinks = d.pop("uplinks", UNSET)

        peak_devices = d.pop("peakDevices", UNSET)

        gb_month = d.pop("gbMonth", UNSET)

        peak_gb = d.pop("peakGb", UNSET)

        retention_days = d.pop("retentionDays", UNSET)

        sims = d.pop("sims", UNSET)

        agent_tokens = d.pop("agentTokens", UNSET)

        statement_usage = cls(
            uplinks=uplinks,
            peak_devices=peak_devices,
            gb_month=gb_month,
            peak_gb=peak_gb,
            retention_days=retention_days,
            sims=sims,
            agent_tokens=agent_tokens,
        )

        statement_usage.additional_properties = d
        return statement_usage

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
