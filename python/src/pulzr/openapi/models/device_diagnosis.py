from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_diagnosis_outcome_source_type_0 import (
    DeviceDiagnosisOutcomeSourceType0,
    check_device_diagnosis_outcome_source_type_0,
)
from ..models.device_diagnosis_outcome_type_0 import (
    DeviceDiagnosisOutcomeType0,
    check_device_diagnosis_outcome_type_0,
)
from ..models.device_diagnosis_source import (
    DeviceDiagnosisSource,
    check_device_diagnosis_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_diagnosis_alternative import DeviceDiagnosisAlternative
    from ..models.device_diagnosis_evidence_item import DeviceDiagnosisEvidenceItem
    from ..models.device_diagnosis_hypothesis_type_0 import (
        DeviceDiagnosisHypothesisType0,
    )
    from ..models.device_diagnosis_recovery_type_0 import DeviceDiagnosisRecoveryType0


T = TypeVar("T", bound="DeviceDiagnosis")


@_attrs_define
class DeviceDiagnosis:
    """
    Attributes:
        id (UUID | Unset):
        dev_eui (str | Unset):
        offline_at (datetime.datetime | Unset):
        last_seen (datetime.datetime | Unset):
        diagnosed_at (datetime.datetime | Unset):
        cause (str | Unset): gateway_outage, signal_degraded, battery, codec_error, join_no_uplink, counter_reset,
            fair_use, moved, or unexplained.
        score (float | Unset): 0 to 1. Orders the causes; not a probability.
        source (DeviceDiagnosisSource | Unset):
        summary (str | Unset):
        fix (str | Unset):
        evidence (list[DeviceDiagnosisEvidenceItem] | Unset):
        alternatives (list[DeviceDiagnosisAlternative] | Unset):
        recovered_at (datetime.datetime | None | Unset):
        recovery (DeviceDiagnosisRecoveryType0 | None | Unset): What the device looked like on its first uplink back.
        outcome (DeviceDiagnosisOutcomeType0 | None | Unset):
        outcome_source (DeviceDiagnosisOutcomeSourceType0 | None | Unset):
        outcome_note (None | str | Unset):
        hypothesis (DeviceDiagnosisHypothesisType0 | None | Unset): The model's hypothesis for an unexplained diagnosis;
            `status` is pending until its finding is filed.
    """

    id: UUID | Unset = UNSET
    dev_eui: str | Unset = UNSET
    offline_at: datetime.datetime | Unset = UNSET
    last_seen: datetime.datetime | Unset = UNSET
    diagnosed_at: datetime.datetime | Unset = UNSET
    cause: str | Unset = UNSET
    score: float | Unset = UNSET
    source: DeviceDiagnosisSource | Unset = UNSET
    summary: str | Unset = UNSET
    fix: str | Unset = UNSET
    evidence: list[DeviceDiagnosisEvidenceItem] | Unset = UNSET
    alternatives: list[DeviceDiagnosisAlternative] | Unset = UNSET
    recovered_at: datetime.datetime | None | Unset = UNSET
    recovery: DeviceDiagnosisRecoveryType0 | None | Unset = UNSET
    outcome: DeviceDiagnosisOutcomeType0 | None | Unset = UNSET
    outcome_source: DeviceDiagnosisOutcomeSourceType0 | None | Unset = UNSET
    outcome_note: None | str | Unset = UNSET
    hypothesis: DeviceDiagnosisHypothesisType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_diagnosis_hypothesis_type_0 import (
            DeviceDiagnosisHypothesisType0,  # noqa: PLC0415
        )
        from ..models.device_diagnosis_recovery_type_0 import (
            DeviceDiagnosisRecoveryType0,  # noqa: PLC0415
        )

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        dev_eui = self.dev_eui

        offline_at: str | Unset = UNSET
        if not isinstance(self.offline_at, Unset):
            offline_at = self.offline_at.isoformat()

        last_seen: str | Unset = UNSET
        if not isinstance(self.last_seen, Unset):
            last_seen = self.last_seen.isoformat()

        diagnosed_at: str | Unset = UNSET
        if not isinstance(self.diagnosed_at, Unset):
            diagnosed_at = self.diagnosed_at.isoformat()

        cause = self.cause

        score = self.score

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        summary = self.summary

        fix = self.fix

        evidence: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.evidence, Unset):
            evidence = []
            for evidence_item_data in self.evidence:
                evidence_item = evidence_item_data.to_dict()
                evidence.append(evidence_item)

        alternatives: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.alternatives, Unset):
            alternatives = []
            for alternatives_item_data in self.alternatives:
                alternatives_item = alternatives_item_data.to_dict()
                alternatives.append(alternatives_item)

        recovered_at: None | str | Unset
        if isinstance(self.recovered_at, Unset):
            recovered_at = UNSET
        elif isinstance(self.recovered_at, datetime.datetime):
            recovered_at = self.recovered_at.isoformat()
        else:
            recovered_at = self.recovered_at

        recovery: dict[str, Any] | None | Unset
        if isinstance(self.recovery, Unset):
            recovery = UNSET
        elif isinstance(self.recovery, DeviceDiagnosisRecoveryType0):
            recovery = self.recovery.to_dict()
        else:
            recovery = self.recovery

        outcome: None | str | Unset
        if isinstance(self.outcome, Unset):
            outcome = UNSET
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        else:
            outcome = self.outcome

        outcome_source: None | str | Unset
        if isinstance(self.outcome_source, Unset):
            outcome_source = UNSET
        elif isinstance(self.outcome_source, str):
            outcome_source = self.outcome_source
        else:
            outcome_source = self.outcome_source

        outcome_note: None | str | Unset
        if isinstance(self.outcome_note, Unset):
            outcome_note = UNSET
        else:
            outcome_note = self.outcome_note

        hypothesis: dict[str, Any] | None | Unset
        if isinstance(self.hypothesis, Unset):
            hypothesis = UNSET
        elif isinstance(self.hypothesis, DeviceDiagnosisHypothesisType0):
            hypothesis = self.hypothesis.to_dict()
        else:
            hypothesis = self.hypothesis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if offline_at is not UNSET:
            field_dict["offlineAt"] = offline_at
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if diagnosed_at is not UNSET:
            field_dict["diagnosedAt"] = diagnosed_at
        if cause is not UNSET:
            field_dict["cause"] = cause
        if score is not UNSET:
            field_dict["score"] = score
        if source is not UNSET:
            field_dict["source"] = source
        if summary is not UNSET:
            field_dict["summary"] = summary
        if fix is not UNSET:
            field_dict["fix"] = fix
        if evidence is not UNSET:
            field_dict["evidence"] = evidence
        if alternatives is not UNSET:
            field_dict["alternatives"] = alternatives
        if recovered_at is not UNSET:
            field_dict["recoveredAt"] = recovered_at
        if recovery is not UNSET:
            field_dict["recovery"] = recovery
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if outcome_source is not UNSET:
            field_dict["outcomeSource"] = outcome_source
        if outcome_note is not UNSET:
            field_dict["outcomeNote"] = outcome_note
        if hypothesis is not UNSET:
            field_dict["hypothesis"] = hypothesis

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_diagnosis_alternative import DeviceDiagnosisAlternative  # noqa: PLC0415
        from ..models.device_diagnosis_evidence_item import DeviceDiagnosisEvidenceItem  # noqa: PLC0415
        from ..models.device_diagnosis_hypothesis_type_0 import (
            DeviceDiagnosisHypothesisType0,  # noqa: PLC0415
        )
        from ..models.device_diagnosis_recovery_type_0 import (
            DeviceDiagnosisRecoveryType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        dev_eui = d.pop("devEui", UNSET)

        _offline_at = d.pop("offlineAt", UNSET)
        offline_at: datetime.datetime | Unset
        if isinstance(_offline_at, Unset):
            offline_at = UNSET
        else:
            offline_at = datetime.datetime.fromisoformat(_offline_at)

        _last_seen = d.pop("lastSeen", UNSET)
        last_seen: datetime.datetime | Unset
        if isinstance(_last_seen, Unset):
            last_seen = UNSET
        else:
            last_seen = datetime.datetime.fromisoformat(_last_seen)

        _diagnosed_at = d.pop("diagnosedAt", UNSET)
        diagnosed_at: datetime.datetime | Unset
        if isinstance(_diagnosed_at, Unset):
            diagnosed_at = UNSET
        else:
            diagnosed_at = datetime.datetime.fromisoformat(_diagnosed_at)

        cause = d.pop("cause", UNSET)

        score = d.pop("score", UNSET)

        _source = d.pop("source", UNSET)
        source: DeviceDiagnosisSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_device_diagnosis_source(_source)

        summary = d.pop("summary", UNSET)

        fix = d.pop("fix", UNSET)

        _evidence = d.pop("evidence", UNSET)
        evidence: list[DeviceDiagnosisEvidenceItem] | Unset = UNSET
        if _evidence is not UNSET:
            evidence = []
            for evidence_item_data in _evidence:
                evidence_item = DeviceDiagnosisEvidenceItem.from_dict(
                    evidence_item_data
                )

                evidence.append(evidence_item)

        _alternatives = d.pop("alternatives", UNSET)
        alternatives: list[DeviceDiagnosisAlternative] | Unset = UNSET
        if _alternatives is not UNSET:
            alternatives = []
            for alternatives_item_data in _alternatives:
                alternatives_item = DeviceDiagnosisAlternative.from_dict(
                    alternatives_item_data
                )

                alternatives.append(alternatives_item)

        def _parse_recovered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                recovered_at_type_0 = datetime.datetime.fromisoformat(data)

                return recovered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        recovered_at = _parse_recovered_at(d.pop("recoveredAt", UNSET))

        def _parse_recovery(
            data: object,
        ) -> DeviceDiagnosisRecoveryType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recovery_type_0 = DeviceDiagnosisRecoveryType0.from_dict(data)

                return recovery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceDiagnosisRecoveryType0 | None | Unset, data)

        recovery = _parse_recovery(d.pop("recovery", UNSET))

        def _parse_outcome(data: object) -> DeviceDiagnosisOutcomeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_0 = check_device_diagnosis_outcome_type_0(data)

                return outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceDiagnosisOutcomeType0 | None | Unset, data)

        outcome = _parse_outcome(d.pop("outcome", UNSET))

        def _parse_outcome_source(
            data: object,
        ) -> DeviceDiagnosisOutcomeSourceType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_source_type_0 = check_device_diagnosis_outcome_source_type_0(
                    data
                )

                return outcome_source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceDiagnosisOutcomeSourceType0 | None | Unset, data)

        outcome_source = _parse_outcome_source(d.pop("outcomeSource", UNSET))

        def _parse_outcome_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outcome_note = _parse_outcome_note(d.pop("outcomeNote", UNSET))

        def _parse_hypothesis(
            data: object,
        ) -> DeviceDiagnosisHypothesisType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                hypothesis_type_0 = DeviceDiagnosisHypothesisType0.from_dict(data)

                return hypothesis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceDiagnosisHypothesisType0 | None | Unset, data)

        hypothesis = _parse_hypothesis(d.pop("hypothesis", UNSET))

        device_diagnosis = cls(
            id=id,
            dev_eui=dev_eui,
            offline_at=offline_at,
            last_seen=last_seen,
            diagnosed_at=diagnosed_at,
            cause=cause,
            score=score,
            source=source,
            summary=summary,
            fix=fix,
            evidence=evidence,
            alternatives=alternatives,
            recovered_at=recovered_at,
            recovery=recovery,
            outcome=outcome,
            outcome_source=outcome_source,
            outcome_note=outcome_note,
            hypothesis=hypothesis,
        )

        device_diagnosis.additional_properties = d
        return device_diagnosis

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
