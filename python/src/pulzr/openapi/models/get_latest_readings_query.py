from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetLatestReadingsQuery")


@_attrs_define
class GetLatestReadingsQuery:
    """
    Attributes:
        quantity (str | Unset): A quantity id from /api/v1/quantities.
        channel (str | Unset): With `quantity`: one channel, e.g. `probe1`.
        devices (str | Unset): Comma-separated DevEUIs.
        application_id (UUID | Unset):
        device_type_id (UUID | Unset):
    """

    quantity: str | Unset = UNSET
    channel: str | Unset = UNSET
    devices: str | Unset = UNSET
    application_id: UUID | Unset = UNSET
    device_type_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quantity = self.quantity

        channel = self.channel

        devices = self.devices

        application_id: str | Unset = UNSET
        if not isinstance(self.application_id, Unset):
            application_id = str(self.application_id)

        device_type_id: str | Unset = UNSET
        if not isinstance(self.device_type_id, Unset):
            device_type_id = str(self.device_type_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if channel is not UNSET:
            field_dict["channel"] = channel
        if devices is not UNSET:
            field_dict["devices"] = devices
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quantity = d.pop("quantity", UNSET)

        channel = d.pop("channel", UNSET)

        devices = d.pop("devices", UNSET)

        _application_id = d.pop("applicationId", UNSET)
        application_id: UUID | Unset
        if isinstance(_application_id, Unset):
            application_id = UNSET
        else:
            application_id = UUID(_application_id)

        _device_type_id = d.pop("deviceTypeId", UNSET)
        device_type_id: UUID | Unset
        if isinstance(_device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = UUID(_device_type_id)

        get_latest_readings_query = cls(
            quantity=quantity,
            channel=channel,
            devices=devices,
            application_id=application_id,
            device_type_id=device_type_id,
        )

        get_latest_readings_query.additional_properties = d
        return get_latest_readings_query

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
