from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListDeviceCatalogsResponseResultItem")


@_attrs_define
class ListDeviceCatalogsResponseResultItem:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        license_ (str | Unset):
        url (str | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    license_: str | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        license_ = self.license_

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if license_ is not UNSET:
            field_dict["license"] = license_
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        license_ = d.pop("license", UNSET)

        url = d.pop("url", UNSET)

        list_device_catalogs_response_result_item = cls(
            id=id,
            name=name,
            license_=license_,
            url=url,
        )

        list_device_catalogs_response_result_item.additional_properties = d
        return list_device_catalogs_response_result_item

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
