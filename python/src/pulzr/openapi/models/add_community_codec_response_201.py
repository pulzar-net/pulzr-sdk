from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddCommunityCodecResponse201")


@_attrs_define
class AddCommunityCodecResponse201:
    """
    Attributes:
        device_type_id (UUID | Unset):
        vendor (str | Unset):
        model (str | Unset):
    """

    device_type_id: UUID | Unset = UNSET
    vendor: str | Unset = UNSET
    model: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_type_id: str | Unset = UNSET
        if not isinstance(self.device_type_id, Unset):
            device_type_id = str(self.device_type_id)

        vendor = self.vendor

        model = self.model

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _device_type_id = d.pop("deviceTypeId", UNSET)
        device_type_id: UUID | Unset
        if isinstance(_device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = UUID(_device_type_id)

        vendor = d.pop("vendor", UNSET)

        model = d.pop("model", UNSET)

        add_community_codec_response_201 = cls(
            device_type_id=device_type_id,
            vendor=vendor,
            model=model,
        )

        add_community_codec_response_201.additional_properties = d
        return add_community_codec_response_201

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
