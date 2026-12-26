from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.message import Message
    from ..models.page_context import PageContext
    from ..models.pending import Pending
    from ..models.run import Run
    from ..models.thread_last_run import ThreadLastRun


T = TypeVar("T", bound="ThreadDetail")


@_attrs_define
class ThreadDetail:
    """
    Attributes:
        id (UUID):
        title (str):
        page_context (None | PageContext):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        last_run (None | ThreadLastRun):
        messages (list[Message]):
        runs (list[Run]):
        pending (None | Pending):
    """

    id: UUID
    title: str
    page_context: None | PageContext
    created_at: datetime.datetime
    updated_at: datetime.datetime
    last_run: None | ThreadLastRun
    messages: list[Message]
    runs: list[Run]
    pending: None | Pending
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.page_context import PageContext  # noqa: PLC0415
        from ..models.pending import Pending  # noqa: PLC0415
        from ..models.thread_last_run import ThreadLastRun  # noqa: PLC0415

        id = str(self.id)

        title = self.title

        page_context: dict[str, Any] | None
        if isinstance(self.page_context, PageContext):
            page_context = self.page_context.to_dict()
        else:
            page_context = self.page_context

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        last_run: dict[str, Any] | None
        if isinstance(self.last_run, ThreadLastRun):
            last_run = self.last_run.to_dict()
        else:
            last_run = self.last_run

        messages = []
        for messages_item_data in self.messages:
            messages_item = messages_item_data.to_dict()
            messages.append(messages_item)

        runs = []
        for runs_item_data in self.runs:
            runs_item = runs_item_data.to_dict()
            runs.append(runs_item)

        pending: dict[str, Any] | None
        if isinstance(self.pending, Pending):
            pending = self.pending.to_dict()
        else:
            pending = self.pending

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "pageContext": page_context,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "lastRun": last_run,
                "messages": messages,
                "runs": runs,
                "pending": pending,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.message import Message  # noqa: PLC0415
        from ..models.page_context import PageContext  # noqa: PLC0415
        from ..models.pending import Pending  # noqa: PLC0415
        from ..models.run import Run  # noqa: PLC0415
        from ..models.thread_last_run import ThreadLastRun  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        title = d.pop("title")

        def _parse_page_context(data: object) -> None | PageContext:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                page_context_type_0 = PageContext.from_dict(data)

                return page_context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PageContext, data)

        page_context = _parse_page_context(d.pop("pageContext"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        def _parse_last_run(data: object) -> None | ThreadLastRun:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_run_type_0 = ThreadLastRun.from_dict(data)

                return last_run_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ThreadLastRun, data)

        last_run = _parse_last_run(d.pop("lastRun"))

        messages = []
        _messages = d.pop("messages")
        for messages_item_data in _messages:
            messages_item = Message.from_dict(messages_item_data)

            messages.append(messages_item)

        runs = []
        _runs = d.pop("runs")
        for runs_item_data in _runs:
            runs_item = Run.from_dict(runs_item_data)

            runs.append(runs_item)

        def _parse_pending(data: object) -> None | Pending:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pending_type_0 = Pending.from_dict(data)

                return pending_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Pending, data)

        pending = _parse_pending(d.pop("pending"))

        thread_detail = cls(
            id=id,
            title=title,
            page_context=page_context,
            created_at=created_at,
            updated_at=updated_at,
            last_run=last_run,
            messages=messages,
            runs=runs,
            pending=pending,
        )

        thread_detail.additional_properties = d
        return thread_detail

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
