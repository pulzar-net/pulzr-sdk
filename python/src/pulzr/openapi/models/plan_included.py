from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlanIncluded")


@_attrs_define
class PlanIncluded:
    """
    Attributes:
        devices (int | Unset):
        storage_gb (str | Unset):
        uplinks (int | Unset):
        agent_tokens (int | Unset):
    """

    devices: int | Unset = UNSET
    storage_gb: str | Unset = UNSET
    uplinks: int | Unset = UNSET
    agent_tokens: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        devices = self.devices

        storage_gb = self.storage_gb

        uplinks = self.uplinks

        agent_tokens = self.agent_tokens

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if devices is not UNSET:
            field_dict["devices"] = devices
        if storage_gb is not UNSET:
            field_dict["storageGb"] = storage_gb
        if uplinks is not UNSET:
            field_dict["uplinks"] = uplinks
        if agent_tokens is not UNSET:
            field_dict["agentTokens"] = agent_tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        devices = d.pop("devices", UNSET)

        storage_gb = d.pop("storageGb", UNSET)

        uplinks = d.pop("uplinks", UNSET)

        agent_tokens = d.pop("agentTokens", UNSET)

        plan_included = cls(
            devices=devices,
            storage_gb=storage_gb,
            uplinks=uplinks,
            agent_tokens=agent_tokens,
        )

        plan_included.additional_properties = d
        return plan_included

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
