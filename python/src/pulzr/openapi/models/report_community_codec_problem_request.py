from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportCommunityCodecProblemRequest")


@_attrs_define
class ReportCommunityCodecProblemRequest:
    """
    Attributes:
        happened (str):
        title (str | Unset):
        expected (str | Unset):
        command (str | Unset):
        evidence (Any | Unset):
    """

    happened: str
    title: str | Unset = UNSET
    expected: str | Unset = UNSET
    command: str | Unset = UNSET
    evidence: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        happened = self.happened

        title = self.title

        expected = self.expected

        command = self.command

        evidence = self.evidence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "happened": happened,
            }
        )
        if title is not UNSET:
            field_dict["title"] = title
        if expected is not UNSET:
            field_dict["expected"] = expected
        if command is not UNSET:
            field_dict["command"] = command
        if evidence is not UNSET:
            field_dict["evidence"] = evidence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        happened = d.pop("happened")

        title = d.pop("title", UNSET)

        expected = d.pop("expected", UNSET)

        command = d.pop("command", UNSET)

        evidence = d.pop("evidence", UNSET)

        report_community_codec_problem_request = cls(
            happened=happened,
            title=title,
            expected=expected,
            command=command,
            evidence=evidence,
        )

        report_community_codec_problem_request.additional_properties = d
        return report_community_codec_problem_request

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
