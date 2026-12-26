from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingDeviceInput")


@_attrs_define
class OnboardingDeviceInput:
    """`{devEui, joinEui, appKey, name}`, `{qr, appKey, name}` or, for BLE, `{mac, name}`. JoinEUI defaults to zeros.

    Attributes:
        dev_eui (str | Unset):
        join_eui (str | Unset):
        app_key (str | Unset):
        qr (str | Unset): TR005: `LW:D0:<JoinEUI>:<DevEUI>:<ProfileID>...`
        mac (str | Unset):
        name (str | Unset):
    """

    dev_eui: str | Unset = UNSET
    join_eui: str | Unset = UNSET
    app_key: str | Unset = UNSET
    qr: str | Unset = UNSET
    mac: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        join_eui = self.join_eui

        app_key = self.app_key

        qr = self.qr

        mac = self.mac

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if join_eui is not UNSET:
            field_dict["joinEui"] = join_eui
        if app_key is not UNSET:
            field_dict["appKey"] = app_key
        if qr is not UNSET:
            field_dict["qr"] = qr
        if mac is not UNSET:
            field_dict["mac"] = mac
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        join_eui = d.pop("joinEui", UNSET)

        app_key = d.pop("appKey", UNSET)

        qr = d.pop("qr", UNSET)

        mac = d.pop("mac", UNSET)

        name = d.pop("name", UNSET)

        onboarding_device_input = cls(
            dev_eui=dev_eui,
            join_eui=join_eui,
            app_key=app_key,
            qr=qr,
            mac=mac,
            name=name,
        )

        onboarding_device_input.additional_properties = d
        return onboarding_device_input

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
