from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListRelaysResponseResultItem")


@_attrs_define
class ListRelaysResponseResultItem:
    """
    Attributes:
        dev_eui (str | Unset):
        name (str | Unset):
        application_id (str | Unset):
        application_name (str | Unset):
        device_count (int | Unset):
    """

    dev_eui: str | Unset = UNSET
    name: str | Unset = UNSET
    application_id: str | Unset = UNSET
    application_name: str | Unset = UNSET
    device_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name = self.name

        application_id = self.application_id

        application_name = self.application_name

        device_count = self.device_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if name is not UNSET:
            field_dict["name"] = name
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if application_name is not UNSET:
            field_dict["applicationName"] = application_name
        if device_count is not UNSET:
            field_dict["deviceCount"] = device_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        name = d.pop("name", UNSET)

        application_id = d.pop("applicationId", UNSET)

        application_name = d.pop("applicationName", UNSET)

        device_count = d.pop("deviceCount", UNSET)

        list_relays_response_result_item = cls(
            dev_eui=dev_eui,
            name=name,
            application_id=application_id,
            application_name=application_name,
            device_count=device_count,
        )

        list_relays_response_result_item.additional_properties = d
        return list_relays_response_result_item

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
