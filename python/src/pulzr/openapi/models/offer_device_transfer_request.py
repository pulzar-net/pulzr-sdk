from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OfferDeviceTransferRequest")


@_attrs_define
class OfferDeviceTransferRequest:
    """
    Attributes:
        to_org (str):
        confirm (str):
        dev_eui (str | Unset):
        dev_euis (list[str] | Unset):
        application (str | Unset):
        expires_in_days (int | Unset):
        note (str | Unset):
    """

    to_org: str
    confirm: str
    dev_eui: str | Unset = UNSET
    dev_euis: list[str] | Unset = UNSET
    application: str | Unset = UNSET
    expires_in_days: int | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        to_org = self.to_org

        confirm = self.confirm

        dev_eui = self.dev_eui

        dev_euis: list[str] | Unset = UNSET
        if not isinstance(self.dev_euis, Unset):
            dev_euis = self.dev_euis

        application = self.application

        expires_in_days = self.expires_in_days

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "toOrg": to_org,
                "confirm": confirm,
            }
        )
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if dev_euis is not UNSET:
            field_dict["devEuis"] = dev_euis
        if application is not UNSET:
            field_dict["application"] = application
        if expires_in_days is not UNSET:
            field_dict["expiresInDays"] = expires_in_days
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        to_org = d.pop("toOrg")

        confirm = d.pop("confirm")

        dev_eui = d.pop("devEui", UNSET)

        dev_euis = cast(list[str], d.pop("devEuis", UNSET))

        application = d.pop("application", UNSET)

        expires_in_days = d.pop("expiresInDays", UNSET)

        note = d.pop("note", UNSET)

        offer_device_transfer_request = cls(
            to_org=to_org,
            confirm=confirm,
            dev_eui=dev_eui,
            dev_euis=dev_euis,
            application=application,
            expires_in_days=expires_in_days,
            note=note,
        )

        offer_device_transfer_request.additional_properties = d
        return offer_device_transfer_request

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
