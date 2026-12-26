from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RoamingPolicyProfile")


@_attrs_define
class RoamingPolicyProfile:
    """
    Attributes:
        id (str):
        allow_roaming (bool):
        name (None | str | Unset):
        region (None | str | Unset):
        device_type_name (None | str | Unset): "Vendor Model" of the type deployed to the profile; null where none is.
    """

    id: str
    allow_roaming: bool
    name: None | str | Unset = UNSET
    region: None | str | Unset = UNSET
    device_type_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        allow_roaming = self.allow_roaming

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        device_type_name: None | str | Unset
        if isinstance(self.device_type_name, Unset):
            device_type_name = UNSET
        else:
            device_type_name = self.device_type_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "allowRoaming": allow_roaming,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if region is not UNSET:
            field_dict["region"] = region
        if device_type_name is not UNSET:
            field_dict["deviceTypeName"] = device_type_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        allow_roaming = d.pop("allowRoaming")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        def _parse_device_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_name = _parse_device_type_name(d.pop("deviceTypeName", UNSET))

        roaming_policy_profile = cls(
            id=id,
            allow_roaming=allow_roaming,
            name=name,
            region=region,
            device_type_name=device_type_name,
        )

        roaming_policy_profile.additional_properties = d
        return roaming_policy_profile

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
