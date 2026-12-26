from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_type_transfer_previous_owner_kept import (
    DeviceTypeTransferPreviousOwnerKept,
    check_device_type_transfer_previous_owner_kept,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceTypeTransferPreviousOwner")


@_attrs_define
class DeviceTypeTransferPreviousOwner:
    """
    Attributes:
        alias (str | Unset):
        name (str | Unset):
        kept (DeviceTypeTransferPreviousOwnerKept | Unset):
    """

    alias: str | Unset = UNSET
    name: str | Unset = UNSET
    kept: DeviceTypeTransferPreviousOwnerKept | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias = self.alias

        name = self.name

        kept: str | Unset = UNSET
        if not isinstance(self.kept, Unset):
            kept = self.kept

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alias is not UNSET:
            field_dict["alias"] = alias
        if name is not UNSET:
            field_dict["name"] = name
        if kept is not UNSET:
            field_dict["kept"] = kept

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alias = d.pop("alias", UNSET)

        name = d.pop("name", UNSET)

        _kept = d.pop("kept", UNSET)
        kept: DeviceTypeTransferPreviousOwnerKept | Unset
        if isinstance(_kept, Unset):
            kept = UNSET
        else:
            kept = check_device_type_transfer_previous_owner_kept(_kept)

        device_type_transfer_previous_owner = cls(
            alias=alias,
            name=name,
            kept=kept,
        )

        device_type_transfer_previous_owner.additional_properties = d
        return device_type_transfer_previous_owner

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
