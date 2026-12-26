from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_findings_query_severity import (
    ListFindingsQuerySeverity,
    check_list_findings_query_severity,
)
from ..models.list_findings_query_status import (
    ListFindingsQueryStatus,
    check_list_findings_query_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListFindingsQuery")


@_attrs_define
class ListFindingsQuery:
    """
    Attributes:
        status (ListFindingsQueryStatus | Unset):
        severity (ListFindingsQuerySeverity | Unset):
        agent (UUID | Unset): Agent id.
    """

    status: ListFindingsQueryStatus | Unset = UNSET
    severity: ListFindingsQuerySeverity | Unset = UNSET
    agent: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity

        agent: str | Unset = UNSET
        if not isinstance(self.agent, Unset):
            agent = str(self.agent)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if severity is not UNSET:
            field_dict["severity"] = severity
        if agent is not UNSET:
            field_dict["agent"] = agent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: ListFindingsQueryStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_list_findings_query_status(_status)

        _severity = d.pop("severity", UNSET)
        severity: ListFindingsQuerySeverity | Unset
        if isinstance(_severity, Unset):
            severity = UNSET
        else:
            severity = check_list_findings_query_severity(_severity)

        _agent = d.pop("agent", UNSET)
        agent: UUID | Unset
        if isinstance(_agent, Unset):
            agent = UNSET
        else:
            agent = UUID(_agent)

        list_findings_query = cls(
            status=status,
            severity=severity,
            agent=agent,
        )

        list_findings_query.additional_properties = d
        return list_findings_query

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
