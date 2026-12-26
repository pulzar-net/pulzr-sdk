from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGatewayDevicesResponseSilentItem")


@_attrs_define
class GetGatewayDevicesResponseSilentItem:
    """
    Attributes:
        dev_eui (str | Unset):
        name (None | str | Unset):
        application (None | str | Unset):
        profile (None | str | Unset): The LNS device profile's stored name.
        device_type_name (None | str | Unset): "Vendor Model" of the type deployed to its profile; null where none is.
        created_at (None | str | Unset):
    """

    dev_eui: str | Unset = UNSET
    name: None | str | Unset = UNSET
    application: None | str | Unset = UNSET
    profile: None | str | Unset = UNSET
    device_type_name: None | str | Unset = UNSET
    created_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        application: None | str | Unset
        if isinstance(self.application, Unset):
            application = UNSET
        else:
            application = self.application

        profile: None | str | Unset
        if isinstance(self.profile, Unset):
            profile = UNSET
        else:
            profile = self.profile

        device_type_name: None | str | Unset
        if isinstance(self.device_type_name, Unset):
            device_type_name = UNSET
        else:
            device_type_name = self.device_type_name

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if name is not UNSET:
            field_dict["name"] = name
        if application is not UNSET:
            field_dict["application"] = application
        if profile is not UNSET:
            field_dict["profile"] = profile
        if device_type_name is not UNSET:
            field_dict["deviceTypeName"] = device_type_name
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_application(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        application = _parse_application(d.pop("application", UNSET))

        def _parse_profile(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile = _parse_profile(d.pop("profile", UNSET))

        def _parse_device_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_name = _parse_device_type_name(d.pop("deviceTypeName", UNSET))

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))

        get_gateway_devices_response_silent_item = cls(
            dev_eui=dev_eui,
            name=name,
            application=application,
            profile=profile,
            device_type_name=device_type_name,
            created_at=created_at,
        )

        get_gateway_devices_response_silent_item.additional_properties = d
        return get_gateway_devices_response_silent_item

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
