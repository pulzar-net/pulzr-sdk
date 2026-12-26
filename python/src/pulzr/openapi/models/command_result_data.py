from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.command_result_data_result import (
    CommandResultDataResult,
    check_command_result_data_result,
)

if TYPE_CHECKING:
    from ..models.command_result_data_response import CommandResultDataResponse
    from ..models.event_device import EventDevice


T = TypeVar("T", bound="CommandResultData")


@_attrs_define
class CommandResultData:
    """An IP device answered a command, or did not in time.

    Attributes:
        device (EventDevice): `data.device` in every device event. Any field but `devEui` may be null when it was not
            known at the time.
        command (str):
        id (int):
        result (CommandResultDataResult):
        reason (None | str):
        response (CommandResultDataResponse | None):
        sent_by (None | str):
    """

    device: EventDevice
    command: str
    id: int
    result: CommandResultDataResult
    reason: None | str
    response: CommandResultDataResponse | None
    sent_by: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.command_result_data_response import CommandResultDataResponse  # noqa: PLC0415

        device = self.device.to_dict()

        command = self.command

        id = self.id

        result: str = self.result

        reason: None | str
        reason = self.reason

        response: dict[str, Any] | None
        if isinstance(self.response, CommandResultDataResponse):
            response = self.response.to_dict()
        else:
            response = self.response

        sent_by: None | str
        sent_by = self.sent_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device": device,
                "command": command,
                "id": id,
                "result": result,
                "reason": reason,
                "response": response,
                "sentBy": sent_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.command_result_data_response import CommandResultDataResponse  # noqa: PLC0415
        from ..models.event_device import EventDevice  # noqa: PLC0415

        d = dict(src_dict)
        device = EventDevice.from_dict(d.pop("device"))

        command = d.pop("command")

        id = d.pop("id")

        result = check_command_result_data_result(d.pop("result"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_response(data: object) -> CommandResultDataResponse | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_type_0 = CommandResultDataResponse.from_dict(data)

                return response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommandResultDataResponse | None, data)

        response = _parse_response(d.pop("response"))

        def _parse_sent_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sent_by = _parse_sent_by(d.pop("sentBy"))

        command_result_data = cls(
            device=device,
            command=command,
            id=id,
            result=result,
            reason=reason,
            response=response,
            sent_by=sent_by,
        )

        command_result_data.additional_properties = d
        return command_result_data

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
