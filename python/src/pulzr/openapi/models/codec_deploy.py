from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CodecDeploy")


@_attrs_define
class CodecDeploy:
    """
    Attributes:
        commit (str | Unset): Defaults to the tip.
        device_profile_id (UUID | Unset): LoRaWAN only, and required there.
    """

    commit: str | Unset = UNSET
    device_profile_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        commit = self.commit

        device_profile_id: str | Unset = UNSET
        if not isinstance(self.device_profile_id, Unset):
            device_profile_id = str(self.device_profile_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if commit is not UNSET:
            field_dict["commit"] = commit
        if device_profile_id is not UNSET:
            field_dict["deviceProfileId"] = device_profile_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        commit = d.pop("commit", UNSET)

        _device_profile_id = d.pop("deviceProfileId", UNSET)
        device_profile_id: UUID | Unset
        if isinstance(_device_profile_id, Unset):
            device_profile_id = UNSET
        else:
            device_profile_id = UUID(_device_profile_id)

        codec_deploy = cls(
            commit=commit,
            device_profile_id=device_profile_id,
        )

        codec_deploy.additional_properties = d
        return codec_deploy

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
