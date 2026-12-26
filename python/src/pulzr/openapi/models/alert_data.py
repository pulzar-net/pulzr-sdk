from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.alert_data_action import AlertDataAction
    from ..models.alert_data_alert import AlertDataAlert
    from ..models.alert_data_arguments import AlertDataArguments
    from ..models.alert_data_device import AlertDataDevice


T = TypeVar("T", bound="AlertData")


@_attrs_define
class AlertData:
    """`alert.triggered` and `alert.resolved`, sent only to the endpoint an alert's webhook action names; never in the log.
    /docs/alerts.

        Attributes:
            alert (AlertDataAlert):
            action (AlertDataAction):
            test (bool):
            arguments (AlertDataArguments): The action's own, filled in.
            devices (list[AlertDataDevice]):
    """

    alert: AlertDataAlert
    action: AlertDataAction
    test: bool
    arguments: AlertDataArguments
    devices: list[AlertDataDevice]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alert = self.alert.to_dict()

        action = self.action.to_dict()

        test = self.test

        arguments = self.arguments.to_dict()

        devices = []
        for devices_item_data in self.devices:
            devices_item = devices_item_data.to_dict()
            devices.append(devices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alert": alert,
                "action": action,
                "test": test,
                "arguments": arguments,
                "devices": devices,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.alert_data_action import AlertDataAction  # noqa: PLC0415
        from ..models.alert_data_alert import AlertDataAlert  # noqa: PLC0415
        from ..models.alert_data_arguments import AlertDataArguments  # noqa: PLC0415
        from ..models.alert_data_device import AlertDataDevice  # noqa: PLC0415

        d = dict(src_dict)
        alert = AlertDataAlert.from_dict(d.pop("alert"))

        action = AlertDataAction.from_dict(d.pop("action"))

        test = d.pop("test")

        arguments = AlertDataArguments.from_dict(d.pop("arguments"))

        devices = []
        _devices = d.pop("devices")
        for devices_item_data in _devices:
            devices_item = AlertDataDevice.from_dict(devices_item_data)

            devices.append(devices_item)

        alert_data = cls(
            alert=alert,
            action=action,
            test=test,
            arguments=arguments,
            devices=devices,
        )

        alert_data.additional_properties = d
        return alert_data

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
