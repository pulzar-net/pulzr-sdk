from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.message_role import MessageRole, check_message_role

if TYPE_CHECKING:
    from ..models.message_content_item import MessageContentItem


T = TypeVar("T", bound="Message")


@_attrs_define
class Message:
    """
    Attributes:
        seq (int):
        role (MessageRole):
        content (list[MessageContentItem]): Anthropic content blocks, verbatim: `text`, `thinking`, `redacted_thinking`,
            `tool_use`, `tool_result`.
        created_at (datetime.datetime):
        run_id (None | UUID):
    """

    seq: int
    role: MessageRole
    content: list[MessageContentItem]
    created_at: datetime.datetime
    run_id: None | UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        seq = self.seq

        role: str = self.role

        content = []
        for content_item_data in self.content:
            content_item = content_item_data.to_dict()
            content.append(content_item)

        created_at = self.created_at.isoformat()

        run_id: None | str
        if isinstance(self.run_id, UUID):
            run_id = str(self.run_id)
        else:
            run_id = self.run_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "seq": seq,
                "role": role,
                "content": content,
                "createdAt": created_at,
                "runId": run_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.message_content_item import MessageContentItem  # noqa: PLC0415

        d = dict(src_dict)
        seq = d.pop("seq")

        role = check_message_role(d.pop("role"))

        content = []
        _content = d.pop("content")
        for content_item_data in _content:
            content_item = MessageContentItem.from_dict(content_item_data)

            content.append(content_item)

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_run_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                run_id_type_0 = UUID(data)

                return run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        run_id = _parse_run_id(d.pop("runId"))

        message = cls(
            seq=seq,
            role=role,
            content=content,
            created_at=created_at,
            run_id=run_id,
        )

        message.additional_properties = d
        return message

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
