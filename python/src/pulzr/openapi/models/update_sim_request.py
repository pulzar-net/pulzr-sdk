from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateSimRequest")


@_attrs_define
class UpdateSimRequest:
    """
    Attributes:
        enabled (bool | Unset):
        imei_lock (bool | Unset):
        label (str | Unset):
    """

    enabled: bool | Unset = UNSET
    imei_lock: bool | Unset = UNSET
    label: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        imei_lock = self.imei_lock

        label = self.label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if imei_lock is not UNSET:
            field_dict["imeiLock"] = imei_lock
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        imei_lock = d.pop("imeiLock", UNSET)

        label = d.pop("label", UNSET)

        update_sim_request = cls(
            enabled=enabled,
            imei_lock=imei_lock,
            label=label,
        )

        update_sim_request.additional_properties = d
        return update_sim_request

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
