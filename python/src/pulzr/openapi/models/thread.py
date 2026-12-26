from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.page_context import PageContext
    from ..models.thread_last_run import ThreadLastRun


T = TypeVar("T", bound="Thread")


@_attrs_define
class Thread:
    """
    Attributes:
        id (UUID):
        title (str):
        page_context (None | PageContext):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        last_run (None | ThreadLastRun):
    """

    id: UUID
    title: str
    page_context: None | PageContext
    created_at: datetime.datetime
    updated_at: datetime.datetime
    last_run: None | ThreadLastRun
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.page_context import PageContext  # noqa: PLC0415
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
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.page_context import PageContext  # noqa: PLC0415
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

        thread = cls(
            id=id,
            title=title,
            page_context=page_context,
            created_at=created_at,
            updated_at=updated_at,
            last_run=last_run,
        )

        thread.additional_properties = d
        return thread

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
