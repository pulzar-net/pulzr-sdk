from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.catalog_device_radio import CatalogDeviceRadio, check_catalog_device_radio
from ..types import UNSET, Unset

T = TypeVar("T", bound="CatalogDevice")


@_attrs_define
class CatalogDevice:
    """
    Attributes:
        radio (CatalogDeviceRadio):
        maker (str):
        model (str): The model as the catalog files it (for LoRaWAN, its device id).
        name (str):
        photo (str | Unset): Absent when the catalog has no photo of it.
    """

    radio: CatalogDeviceRadio
    maker: str
    model: str
    name: str
    photo: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        radio: str = self.radio

        maker = self.maker

        model = self.model

        name = self.name

        photo = self.photo

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "radio": radio,
                "maker": maker,
                "model": model,
                "name": name,
            }
        )
        if photo is not UNSET:
            field_dict["photo"] = photo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        radio = check_catalog_device_radio(d.pop("radio"))

        maker = d.pop("maker")

        model = d.pop("model")

        name = d.pop("name")

        photo = d.pop("photo", UNSET)

        catalog_device = cls(
            radio=radio,
            maker=maker,
            model=model,
            name=name,
            photo=photo,
        )

        catalog_device.additional_properties = d
        return catalog_device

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
