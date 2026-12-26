from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalDecisionsDecision")


@_attrs_define
class ApprovalDecisionsDecision:
    """
    Attributes:
        tool_use_id (str):
        approve (bool):
        confirm (str | Unset): Required to approve a destructive call; the approval's `confirm`.
    """

    tool_use_id: str
    approve: bool
    confirm: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tool_use_id = self.tool_use_id

        approve = self.approve

        confirm = self.confirm

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "toolUseId": tool_use_id,
                "approve": approve,
            }
        )
        if confirm is not UNSET:
            field_dict["confirm"] = confirm

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tool_use_id = d.pop("toolUseId")

        approve = d.pop("approve")

        confirm = d.pop("confirm", UNSET)

        approval_decisions_decision = cls(
            tool_use_id=tool_use_id,
            approve=approve,
            confirm=confirm,
        )

        approval_decisions_decision.additional_properties = d
        return approval_decisions_decision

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
