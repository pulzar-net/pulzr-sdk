from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.downlink_queue_item_command_params import (
        DownlinkQueueItemCommandParams,
    )


T = TypeVar("T", bound="DownlinkQueueItemCommand")


@_attrs_define
class DownlinkQueueItemCommand:
    """The command that queued it; null for a raw downlink.

    Attributes:
        id (str | Unset):
        title (str | Unset):
        params (DownlinkQueueItemCommandParams | Unset):
        sent_by (None | str | Unset):
        sent_at (datetime.datetime | Unset):
    """

    id: str | Unset = UNSET
    title: str | Unset = UNSET
    params: DownlinkQueueItemCommandParams | Unset = UNSET
    sent_by: None | str | Unset = UNSET
    sent_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        sent_by: None | str | Unset
        if isinstance(self.sent_by, Unset):
            sent_by = UNSET
        else:
            sent_by = self.sent_by

        sent_at: str | Unset = UNSET
        if not isinstance(self.sent_at, Unset):
            sent_at = self.sent_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if params is not UNSET:
            field_dict["params"] = params
        if sent_by is not UNSET:
            field_dict["sentBy"] = sent_by
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.downlink_queue_item_command_params import (
            DownlinkQueueItemCommandParams,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        title = d.pop("title", UNSET)

        _params = d.pop("params", UNSET)
        params: DownlinkQueueItemCommandParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = DownlinkQueueItemCommandParams.from_dict(_params)

        def _parse_sent_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sent_by = _parse_sent_by(d.pop("sentBy", UNSET))

        _sent_at = d.pop("sentAt", UNSET)
        sent_at: datetime.datetime | Unset
        if isinstance(_sent_at, Unset):
            sent_at = UNSET
        else:
            sent_at = datetime.datetime.fromisoformat(_sent_at)

        downlink_queue_item_command = cls(
            id=id,
            title=title,
            params=params,
            sent_by=sent_by,
            sent_at=sent_at,
        )

        downlink_queue_item_command.additional_properties = d
        return downlink_queue_item_command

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
