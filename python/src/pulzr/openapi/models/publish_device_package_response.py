from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishDevicePackageResponse")


@_attrs_define
class PublishDevicePackageResponse:
    """
    Attributes:
        hash_ (str | Unset):
        deployed (bool | Unset):
        unmapped (list[str] | Unset): Field mappings the quantity catalogue refused; those fields are kept raw.
    """

    hash_: str | Unset = UNSET
    deployed: bool | Unset = UNSET
    unmapped: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        deployed = self.deployed

        unmapped: list[str] | Unset = UNSET
        if not isinstance(self.unmapped, Unset):
            unmapped = self.unmapped

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if deployed is not UNSET:
            field_dict["deployed"] = deployed
        if unmapped is not UNSET:
            field_dict["unmapped"] = unmapped

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hash_ = d.pop("hash", UNSET)

        deployed = d.pop("deployed", UNSET)

        unmapped = cast(list[str], d.pop("unmapped", UNSET))

        publish_device_package_response = cls(
            hash_=hash_,
            deployed=deployed,
            unmapped=unmapped,
        )

        publish_device_package_response.additional_properties = d
        return publish_device_package_response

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
