from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SearchRepositoryDevicesResponseResultItem")


@_attrs_define
class SearchRepositoryDevicesResponseResultItem:
    """
    Attributes:
        vendor (str):
        vendor_name (str):
        device (str):
        name (str | Unset): The device's name; for a Zigbee device its description, as several models share one.
        model (None | str | Unset): The model code, when the name is something else.
        photo (None | str | Unset): URL of the device's photo (on this API, or Zigbee2MQTT's documentation), or null.
    """

    vendor: str
    vendor_name: str
    device: str
    name: str | Unset = UNSET
    model: None | str | Unset = UNSET
    photo: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vendor = self.vendor

        vendor_name = self.vendor_name

        device = self.device

        name = self.name

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        photo: None | str | Unset
        if isinstance(self.photo, Unset):
            photo = UNSET
        else:
            photo = self.photo

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vendor": vendor,
                "vendorName": vendor_name,
                "device": device,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if model is not UNSET:
            field_dict["model"] = model
        if photo is not UNSET:
            field_dict["photo"] = photo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        vendor = d.pop("vendor")

        vendor_name = d.pop("vendorName")

        device = d.pop("device")

        name = d.pop("name", UNSET)

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        def _parse_photo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo = _parse_photo(d.pop("photo", UNSET))

        search_repository_devices_response_result_item = cls(
            vendor=vendor,
            vendor_name=vendor_name,
            device=device,
            name=name,
            model=model,
            photo=photo,
        )

        search_repository_devices_response_result_item.additional_properties = d
        return search_repository_devices_response_result_item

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
