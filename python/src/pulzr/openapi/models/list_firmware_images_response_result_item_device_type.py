from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListFirmwareImagesResponseResultItemDeviceType")


@_attrs_define
class ListFirmwareImagesResponseResultItemDeviceType:
    """The device type the image is built for; null only on an image uploaded before a type was required, which is not
    deployed until one is set.

        Attributes:
            id (str | Unset):
            vendor (str | Unset):
            model (str | Unset):
    """

    id: str | Unset = UNSET
    vendor: str | Unset = UNSET
    model: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        vendor = self.vendor

        model = self.model

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        vendor = d.pop("vendor", UNSET)

        model = d.pop("model", UNSET)

        list_firmware_images_response_result_item_device_type = cls(
            id=id,
            vendor=vendor,
            model=model,
        )

        list_firmware_images_response_result_item_device_type.additional_properties = d
        return list_firmware_images_response_result_item_device_type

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
