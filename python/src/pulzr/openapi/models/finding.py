from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.finding_severity import FindingSeverity, check_finding_severity
from ..models.finding_status import FindingStatus, check_finding_status

T = TypeVar("T", bound="Finding")


@_attrs_define
class Finding:
    """
    Attributes:
        id (UUID):
        agent_id (None | UUID):
        agent_name (None | str):
        run_id (None | UUID):
        severity (FindingSeverity):
        title (str):
        body (str): Markdown.
        subject (None | str):
        subject_path (None | str): Console path to the subject, when it is a device.
        status (FindingStatus):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        acknowledged_by (None | str):
        resolved_by (None | str):
        resolved_at (datetime.datetime | None):
    """

    id: UUID
    agent_id: None | UUID
    agent_name: None | str
    run_id: None | UUID
    severity: FindingSeverity
    title: str
    body: str
    subject: None | str
    subject_path: None | str
    status: FindingStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    acknowledged_by: None | str
    resolved_by: None | str
    resolved_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        agent_id: None | str
        if isinstance(self.agent_id, UUID):
            agent_id = str(self.agent_id)
        else:
            agent_id = self.agent_id

        agent_name: None | str
        agent_name = self.agent_name

        run_id: None | str
        if isinstance(self.run_id, UUID):
            run_id = str(self.run_id)
        else:
            run_id = self.run_id

        severity: str = self.severity

        title = self.title

        body = self.body

        subject: None | str
        subject = self.subject

        subject_path: None | str
        subject_path = self.subject_path

        status: str = self.status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        acknowledged_by: None | str
        acknowledged_by = self.acknowledged_by

        resolved_by: None | str
        resolved_by = self.resolved_by

        resolved_at: None | str
        if isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "agentId": agent_id,
                "agentName": agent_name,
                "runId": run_id,
                "severity": severity,
                "title": title,
                "body": body,
                "subject": subject,
                "subjectPath": subject_path,
                "status": status,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "acknowledgedBy": acknowledged_by,
                "resolvedBy": resolved_by,
                "resolvedAt": resolved_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_agent_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_id_type_0 = UUID(data)

                return agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        agent_id = _parse_agent_id(d.pop("agentId"))

        def _parse_agent_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        agent_name = _parse_agent_name(d.pop("agentName"))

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

        severity = check_finding_severity(d.pop("severity"))

        title = d.pop("title")

        body = d.pop("body")

        def _parse_subject(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subject = _parse_subject(d.pop("subject"))

        def _parse_subject_path(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subject_path = _parse_subject_path(d.pop("subjectPath"))

        status = check_finding_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        def _parse_acknowledged_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        acknowledged_by = _parse_acknowledged_by(d.pop("acknowledgedBy"))

        def _parse_resolved_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        resolved_by = _parse_resolved_by(d.pop("resolvedBy"))

        def _parse_resolved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)

                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt"))

        finding = cls(
            id=id,
            agent_id=agent_id,
            agent_name=agent_name,
            run_id=run_id,
            severity=severity,
            title=title,
            body=body,
            subject=subject,
            subject_path=subject_path,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            acknowledged_by=acknowledged_by,
            resolved_by=resolved_by,
            resolved_at=resolved_at,
        )

        finding.additional_properties = d
        return finding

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
