from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.alert_data_device_condition import AlertDataDeviceCondition


T = TypeVar("T", bound="AlertDataDevice")


@_attrs_define
class AlertDataDevice:
    """
    Attributes:
        dev_eui (str):
        name (None | str):
        application_id (None | str):
        device_type_id (None | str):
        message (None | str):
        conditions (list[AlertDataDeviceCondition]):
    """

    dev_eui: str
    name: None | str
    application_id: None | str
    device_type_id: None | str
    message: None | str
    conditions: list[AlertDataDeviceCondition]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        name: None | str
        name = self.name

        application_id: None | str
        application_id = self.application_id

        device_type_id: None | str
        device_type_id = self.device_type_id

        message: None | str
        message = self.message

        conditions = []
        for conditions_item_data in self.conditions:
            conditions_item = conditions_item_data.to_dict()
            conditions.append(conditions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "name": name,
                "applicationId": application_id,
                "deviceTypeId": device_type_id,
                "message": message,
                "conditions": conditions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.alert_data_device_condition import AlertDataDeviceCondition  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_application_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        application_id = _parse_application_id(d.pop("applicationId"))

        def _parse_device_type_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId"))

        def _parse_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message = _parse_message(d.pop("message"))

        conditions = []
        _conditions = d.pop("conditions")
        for conditions_item_data in _conditions:
            conditions_item = AlertDataDeviceCondition.from_dict(conditions_item_data)

            conditions.append(conditions_item)

        alert_data_device = cls(
            dev_eui=dev_eui,
            name=name,
            application_id=application_id,
            device_type_id=device_type_id,
            message=message,
            conditions=conditions,
        )

        alert_data_device.additional_properties = d
        return alert_data_device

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
