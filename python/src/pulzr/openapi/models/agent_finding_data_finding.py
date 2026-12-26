from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_finding_data_finding_severity import (
    AgentFindingDataFindingSeverity,
    check_agent_finding_data_finding_severity,
)
from ..models.agent_finding_data_finding_status import (
    AgentFindingDataFindingStatus,
    check_agent_finding_data_finding_status,
)

T = TypeVar("T", bound="AgentFindingDataFinding")


@_attrs_define
class AgentFindingDataFinding:
    """
    Attributes:
        id (str):
        severity (AgentFindingDataFindingSeverity):
        title (str):
        subject (None | str):
        status (AgentFindingDataFindingStatus):
    """

    id: str
    severity: AgentFindingDataFindingSeverity
    title: str
    subject: None | str
    status: AgentFindingDataFindingStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        severity: str = self.severity

        title = self.title

        subject: None | str
        subject = self.subject

        status: str = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "severity": severity,
                "title": title,
                "subject": subject,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        severity = check_agent_finding_data_finding_severity(d.pop("severity"))

        title = d.pop("title")

        def _parse_subject(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subject = _parse_subject(d.pop("subject"))

        status = check_agent_finding_data_finding_status(d.pop("status"))

        agent_finding_data_finding = cls(
            id=id,
            severity=severity,
            title=title,
            subject=subject,
            status=status,
        )

        agent_finding_data_finding.additional_properties = d
        return agent_finding_data_finding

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
