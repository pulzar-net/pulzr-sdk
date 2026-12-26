from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.finding_report_severity import (
    FindingReportSeverity,
    check_finding_report_severity,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="FindingReport")


@_attrs_define
class FindingReport:
    """
    Attributes:
        severity (FindingReportSeverity):
        title (str):
        body (str | Unset): Markdown.
        subject (str | Unset): The device EUI or gateway id. Reports on one subject update one finding.
    """

    severity: FindingReportSeverity
    title: str
    body: str | Unset = UNSET
    subject: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        severity: str = self.severity

        title = self.title

        body = self.body

        subject = self.subject

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "severity": severity,
                "title": title,
            }
        )
        if body is not UNSET:
            field_dict["body"] = body
        if subject is not UNSET:
            field_dict["subject"] = subject

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        severity = check_finding_report_severity(d.pop("severity"))

        title = d.pop("title")

        body = d.pop("body", UNSET)

        subject = d.pop("subject", UNSET)

        finding_report = cls(
            severity=severity,
            title=title,
            body=body,
            subject=subject,
        )

        finding_report.additional_properties = d
        return finding_report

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
