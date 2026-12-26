from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RepositoryVendor")


@_attrs_define
class RepositoryVendor:
    """
    Attributes:
        id (str):
        name (str):
        logo (None | str | Unset): The vendor's logo, when the catalog has one.
        devices (int | None | Unset): How many devices the catalog has from this vendor; null when the catalog cannot
            say without reading every device.
        photos (list[str] | Unset): A few of the vendor's device photos (URLs on this API, WebP, no sign-in needed),
            when the catalog has photos.
    """

    id: str
    name: str
    logo: None | str | Unset = UNSET
    devices: int | None | Unset = UNSET
    photos: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        logo: None | str | Unset
        if isinstance(self.logo, Unset):
            logo = UNSET
        else:
            logo = self.logo

        devices: int | None | Unset
        if isinstance(self.devices, Unset):
            devices = UNSET
        else:
            devices = self.devices

        photos: list[str] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = self.photos

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if logo is not UNSET:
            field_dict["logo"] = logo
        if devices is not UNSET:
            field_dict["devices"] = devices
        if photos is not UNSET:
            field_dict["photos"] = photos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_logo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo = _parse_logo(d.pop("logo", UNSET))

        def _parse_devices(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        devices = _parse_devices(d.pop("devices", UNSET))

        photos = cast(list[str], d.pop("photos", UNSET))

        repository_vendor = cls(
            id=id,
            name=name,
            logo=logo,
            devices=devices,
            photos=photos,
        )

        repository_vendor.additional_properties = d
        return repository_vendor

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
