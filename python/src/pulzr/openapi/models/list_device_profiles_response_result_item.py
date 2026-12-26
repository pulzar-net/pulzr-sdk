from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_device_profiles_response_result_item_codec import (
        ListDeviceProfilesResponseResultItemCodec,
    )


T = TypeVar("T", bound="ListDeviceProfilesResponseResultItem")


@_attrs_define
class ListDeviceProfilesResponseResultItem:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset): The profile's stored name in the LNS.
        region (str | Unset):
        class_b (bool | Unset):
        class_c (bool | Unset):
        device_type_id (None | str | Unset):
        device_type_name (None | str | Unset): "Vendor Model" of the type deployed to the profile.
        codec (ListDeviceProfilesResponseResultItemCodec | Unset): With deviceTypeId only.
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    region: str | Unset = UNSET
    class_b: bool | Unset = UNSET
    class_c: bool | Unset = UNSET
    device_type_id: None | str | Unset = UNSET
    device_type_name: None | str | Unset = UNSET
    codec: ListDeviceProfilesResponseResultItemCodec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        region = self.region

        class_b = self.class_b

        class_c = self.class_c

        device_type_id: None | str | Unset
        if isinstance(self.device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = self.device_type_id

        device_type_name: None | str | Unset
        if isinstance(self.device_type_name, Unset):
            device_type_name = UNSET
        else:
            device_type_name = self.device_type_name

        codec: dict[str, Any] | Unset = UNSET
        if not isinstance(self.codec, Unset):
            codec = self.codec.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if region is not UNSET:
            field_dict["region"] = region
        if class_b is not UNSET:
            field_dict["classB"] = class_b
        if class_c is not UNSET:
            field_dict["classC"] = class_c
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if device_type_name is not UNSET:
            field_dict["deviceTypeName"] = device_type_name
        if codec is not UNSET:
            field_dict["codec"] = codec

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_device_profiles_response_result_item_codec import (
            ListDeviceProfilesResponseResultItemCodec,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        region = d.pop("region", UNSET)

        class_b = d.pop("classB", UNSET)

        class_c = d.pop("classC", UNSET)

        def _parse_device_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId", UNSET))

        def _parse_device_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_name = _parse_device_type_name(d.pop("deviceTypeName", UNSET))

        _codec = d.pop("codec", UNSET)
        codec: ListDeviceProfilesResponseResultItemCodec | Unset
        if isinstance(_codec, Unset):
            codec = UNSET
        else:
            codec = ListDeviceProfilesResponseResultItemCodec.from_dict(_codec)

        list_device_profiles_response_result_item = cls(
            id=id,
            name=name,
            region=region,
            class_b=class_b,
            class_c=class_c,
            device_type_id=device_type_id,
            device_type_name=device_type_name,
            codec=codec,
        )

        list_device_profiles_response_result_item.additional_properties = d
        return list_device_profiles_response_result_item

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
