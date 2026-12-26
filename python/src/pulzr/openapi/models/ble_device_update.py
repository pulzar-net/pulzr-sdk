from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ble_device_update_tags_type_0 import BleDeviceUpdateTagsType0


T = TypeVar("T", bound="BleDeviceUpdate")


@_attrs_define
class BleDeviceUpdate:
    """
    Attributes:
        name (None | str | Unset): Empty or null resets it to the MAC.
        description (None | str | Unset):
        tags (BleDeviceUpdateTagsType0 | None | Unset):
        min_rssi (int | None | Unset):
        application (str | Unset): Application id or name.
        device_type (str | Unset): Device type id or "Vendor Model".
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    tags: BleDeviceUpdateTagsType0 | None | Unset = UNSET
    min_rssi: int | None | Unset = UNSET
    application: str | Unset = UNSET
    device_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ble_device_update_tags_type_0 import BleDeviceUpdateTagsType0  # noqa: PLC0415

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        tags: dict[str, Any] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, BleDeviceUpdateTagsType0):
            tags = self.tags.to_dict()
        else:
            tags = self.tags

        min_rssi: int | None | Unset
        if isinstance(self.min_rssi, Unset):
            min_rssi = UNSET
        else:
            min_rssi = self.min_rssi

        application = self.application

        device_type = self.device_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if tags is not UNSET:
            field_dict["tags"] = tags
        if min_rssi is not UNSET:
            field_dict["minRssi"] = min_rssi
        if application is not UNSET:
            field_dict["application"] = application
        if device_type is not UNSET:
            field_dict["deviceType"] = device_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ble_device_update_tags_type_0 import BleDeviceUpdateTagsType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_tags(data: object) -> BleDeviceUpdateTagsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tags_type_0 = BleDeviceUpdateTagsType0.from_dict(data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BleDeviceUpdateTagsType0 | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_min_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_rssi = _parse_min_rssi(d.pop("minRssi", UNSET))

        application = d.pop("application", UNSET)

        device_type = d.pop("deviceType", UNSET)

        ble_device_update = cls(
            name=name,
            description=description,
            tags=tags,
            min_rssi=min_rssi,
            application=application,
            device_type=device_type,
        )

        ble_device_update.additional_properties = d
        return ble_device_update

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
