from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateDeviceTypeLibraryRequest")


@_attrs_define
class UpdateDeviceTypeLibraryRequest:
    """
    Attributes:
        version (str | Unset):
        commit (str | Unset):
        auto_update (bool | Unset):
    """

    version: str | Unset = UNSET
    commit: str | Unset = UNSET
    auto_update: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        commit = self.commit

        auto_update = self.auto_update

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if version is not UNSET:
            field_dict["version"] = version
        if commit is not UNSET:
            field_dict["commit"] = commit
        if auto_update is not UNSET:
            field_dict["autoUpdate"] = auto_update

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version", UNSET)

        commit = d.pop("commit", UNSET)

        auto_update = d.pop("autoUpdate", UNSET)

        update_device_type_library_request = cls(
            version=version,
            commit=commit,
            auto_update=auto_update,
        )

        update_device_type_library_request.additional_properties = d
        return update_device_type_library_request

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
