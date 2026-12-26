from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.assistant_message_effort import (
    AssistantMessageEffort,
    check_assistant_message_effort,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.page_context import PageContext


T = TypeVar("T", bound="AssistantMessage")


@_attrs_define
class AssistantMessage:
    """
    Attributes:
        text (str):
        page_context (PageContext | Unset): Where the person is in the console, so the assistant knows what "this"
            means.
        auto_approve_writes (bool | Unset): Run write calls without asking. Destructive calls still ask. Default: False.
        effort (AssistantMessageEffort | Unset):  Default: 'medium'.
    """

    text: str
    page_context: PageContext | Unset = UNSET
    auto_approve_writes: bool | Unset = False
    effort: AssistantMessageEffort | Unset = "medium"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        page_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.page_context, Unset):
            page_context = self.page_context.to_dict()

        auto_approve_writes = self.auto_approve_writes

        effort: str | Unset = UNSET
        if not isinstance(self.effort, Unset):
            effort = self.effort

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "text": text,
            }
        )
        if page_context is not UNSET:
            field_dict["pageContext"] = page_context
        if auto_approve_writes is not UNSET:
            field_dict["autoApproveWrites"] = auto_approve_writes
        if effort is not UNSET:
            field_dict["effort"] = effort

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.page_context import PageContext  # noqa: PLC0415

        d = dict(src_dict)
        text = d.pop("text")

        _page_context = d.pop("pageContext", UNSET)
        page_context: PageContext | Unset
        if isinstance(_page_context, Unset):
            page_context = UNSET
        else:
            page_context = PageContext.from_dict(_page_context)

        auto_approve_writes = d.pop("autoApproveWrites", UNSET)

        _effort = d.pop("effort", UNSET)
        effort: AssistantMessageEffort | Unset
        if isinstance(_effort, Unset):
            effort = UNSET
        else:
            effort = check_assistant_message_effort(_effort)

        assistant_message = cls(
            text=text,
            page_context=page_context,
            auto_approve_writes=auto_approve_writes,
            effort=effort,
        )

        assistant_message.additional_properties = d
        return assistant_message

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
