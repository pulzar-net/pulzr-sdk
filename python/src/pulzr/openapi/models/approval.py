from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.approval_class import ApprovalClass, check_approval_class
from ..models.approval_decision_type_0 import (
    ApprovalDecisionType0,
    check_approval_decision_type_0,
)

if TYPE_CHECKING:
    from ..models.approval_input import ApprovalInput


T = TypeVar("T", bound="Approval")


@_attrs_define
class Approval:
    """
    Attributes:
        tool_use_id (str):
        tool (str):
        input_ (ApprovalInput):
        class_ (ApprovalClass):
        confirm (None | str): Destructive only. What the person must type to approve; show it copyable.
        decision (ApprovalDecisionType0 | None):
        decided_by (None | str):
        decided_at (datetime.datetime | None):
    """

    tool_use_id: str
    tool: str
    input_: ApprovalInput
    class_: ApprovalClass
    confirm: None | str
    decision: ApprovalDecisionType0 | None
    decided_by: None | str
    decided_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tool_use_id = self.tool_use_id

        tool = self.tool

        input_ = self.input_.to_dict()

        class_: str = self.class_

        confirm: None | str
        confirm = self.confirm

        decision: None | str
        if isinstance(self.decision, str):
            decision = self.decision
        else:
            decision = self.decision

        decided_by: None | str
        decided_by = self.decided_by

        decided_at: None | str
        if isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "toolUseId": tool_use_id,
                "tool": tool,
                "input": input_,
                "class": class_,
                "confirm": confirm,
                "decision": decision,
                "decidedBy": decided_by,
                "decidedAt": decided_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.approval_input import ApprovalInput  # noqa: PLC0415

        d = dict(src_dict)
        tool_use_id = d.pop("toolUseId")

        tool = d.pop("tool")

        input_ = ApprovalInput.from_dict(d.pop("input"))

        class_ = check_approval_class(d.pop("class"))

        def _parse_confirm(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        confirm = _parse_confirm(d.pop("confirm"))

        def _parse_decision(data: object) -> ApprovalDecisionType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_0 = check_approval_decision_type_0(data)

                return decision_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApprovalDecisionType0 | None, data)

        decision = _parse_decision(d.pop("decision"))

        def _parse_decided_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decided_by = _parse_decided_by(d.pop("decidedBy"))

        def _parse_decided_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)

                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        decided_at = _parse_decided_at(d.pop("decidedAt"))

        approval = cls(
            tool_use_id=tool_use_id,
            tool=tool,
            input_=input_,
            class_=class_,
            confirm=confirm,
            decision=decision,
            decided_by=decided_by,
            decided_at=decided_at,
        )

        approval.additional_properties = d
        return approval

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
