from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.downlink_queue_item_command import DownlinkQueueItemCommand


T = TypeVar("T", bound="DownlinkQueueItem")


@_attrs_define
class DownlinkQueueItem:
    """
    Attributes:
        id (str):
        f_port (int):
        confirmed (bool):
        data (None | str): Base64.
        is_pending (bool): Sent; waiting for the device to confirm.
        f_cnt_down (int | None):
        expires_at (datetime.datetime | None):
        command (DownlinkQueueItemCommand | None): The command that queued it; null for a raw downlink.
    """

    id: str
    f_port: int
    confirmed: bool
    data: None | str
    is_pending: bool
    f_cnt_down: int | None
    expires_at: datetime.datetime | None
    command: DownlinkQueueItemCommand | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.downlink_queue_item_command import DownlinkQueueItemCommand  # noqa: PLC0415

        id = self.id

        f_port = self.f_port

        confirmed = self.confirmed

        data: None | str
        data = self.data

        is_pending = self.is_pending

        f_cnt_down: int | None
        f_cnt_down = self.f_cnt_down

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        command: dict[str, Any] | None
        if isinstance(self.command, DownlinkQueueItemCommand):
            command = self.command.to_dict()
        else:
            command = self.command

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "fPort": f_port,
                "confirmed": confirmed,
                "data": data,
                "isPending": is_pending,
                "fCntDown": f_cnt_down,
                "expiresAt": expires_at,
                "command": command,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.downlink_queue_item_command import DownlinkQueueItemCommand  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        f_port = d.pop("fPort")

        confirmed = d.pop("confirmed")

        def _parse_data(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        data = _parse_data(d.pop("data"))

        is_pending = d.pop("isPending")

        def _parse_f_cnt_down(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        f_cnt_down = _parse_f_cnt_down(d.pop("fCntDown"))

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expiresAt"))

        def _parse_command(data: object) -> DownlinkQueueItemCommand | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                command_type_0 = DownlinkQueueItemCommand.from_dict(data)

                return command_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DownlinkQueueItemCommand | None, data)

        command = _parse_command(d.pop("command"))

        downlink_queue_item = cls(
            id=id,
            f_port=f_port,
            confirmed=confirmed,
            data=data,
            is_pending=is_pending,
            f_cnt_down=f_cnt_down,
            expires_at=expires_at,
            command=command,
        )

        downlink_queue_item.additional_properties = d
        return downlink_queue_item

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
