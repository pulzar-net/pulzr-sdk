from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_commands_transport import (
    DeviceCommandsTransport,
    check_device_commands_transport,
)

if TYPE_CHECKING:
    from ..models.device_command import DeviceCommand
    from ..models.device_type_ref import DeviceTypeRef
    from ..models.sent_command import SentCommand


T = TypeVar("T", bound="DeviceCommands")


@_attrs_define
class DeviceCommands:
    """
    Attributes:
        device_type (DeviceTypeRef | None):
        transport (DeviceCommandsTransport):
        commands (list[DeviceCommand]):
        sent (list[SentCommand]):
    """

    device_type: DeviceTypeRef | None
    transport: DeviceCommandsTransport
    commands: list[DeviceCommand]
    sent: list[SentCommand]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_type_ref import DeviceTypeRef  # noqa: PLC0415

        device_type: dict[str, Any] | None
        if isinstance(self.device_type, DeviceTypeRef):
            device_type = self.device_type.to_dict()
        else:
            device_type = self.device_type

        transport: str = self.transport

        commands = []
        for commands_item_data in self.commands:
            commands_item = commands_item_data.to_dict()
            commands.append(commands_item)

        sent = []
        for sent_item_data in self.sent:
            sent_item = sent_item_data.to_dict()
            sent.append(sent_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deviceType": device_type,
                "transport": transport,
                "commands": commands,
                "sent": sent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_command import DeviceCommand  # noqa: PLC0415
        from ..models.device_type_ref import DeviceTypeRef  # noqa: PLC0415
        from ..models.sent_command import SentCommand  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_device_type(data: object) -> DeviceTypeRef | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                device_type_type_0 = DeviceTypeRef.from_dict(data)

                return device_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceTypeRef | None, data)

        device_type = _parse_device_type(d.pop("deviceType"))

        transport = check_device_commands_transport(d.pop("transport"))

        commands = []
        _commands = d.pop("commands")
        for commands_item_data in _commands:
            commands_item = DeviceCommand.from_dict(commands_item_data)

            commands.append(commands_item)

        sent = []
        _sent = d.pop("sent")
        for sent_item_data in _sent:
            sent_item = SentCommand.from_dict(sent_item_data)

            sent.append(sent_item)

        device_commands = cls(
            device_type=device_type,
            transport=transport,
            commands=commands,
            sent=sent,
        )

        device_commands.additional_properties = d
        return device_commands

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
