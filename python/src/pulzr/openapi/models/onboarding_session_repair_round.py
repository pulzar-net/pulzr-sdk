from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_session_repair_round_failures_item import (
        OnboardingSessionRepairRoundFailuresItem,
    )


T = TypeVar("T", bound="OnboardingSessionRepairRound")


@_attrs_define
class OnboardingSessionRepairRound:
    """
    Attributes:
        round_ (int | Unset):
        at (datetime.datetime | Unset):
        failures (list[OnboardingSessionRepairRoundFailuresItem] | Unset):
        passed_before (int | Unset):
        total (int | Unset):
        notes (str | Unset):
    """

    round_: int | Unset = UNSET
    at: datetime.datetime | Unset = UNSET
    failures: list[OnboardingSessionRepairRoundFailuresItem] | Unset = UNSET
    passed_before: int | Unset = UNSET
    total: int | Unset = UNSET
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        round_ = self.round_

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        failures: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.failures, Unset):
            failures = []
            for failures_item_data in self.failures:
                failures_item = failures_item_data.to_dict()
                failures.append(failures_item)

        passed_before = self.passed_before

        total = self.total

        notes = self.notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if round_ is not UNSET:
            field_dict["round"] = round_
        if at is not UNSET:
            field_dict["at"] = at
        if failures is not UNSET:
            field_dict["failures"] = failures
        if passed_before is not UNSET:
            field_dict["passedBefore"] = passed_before
        if total is not UNSET:
            field_dict["total"] = total
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_session_repair_round_failures_item import (
            OnboardingSessionRepairRoundFailuresItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        round_ = d.pop("round", UNSET)

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        _failures = d.pop("failures", UNSET)
        failures: list[OnboardingSessionRepairRoundFailuresItem] | Unset = UNSET
        if _failures is not UNSET:
            failures = []
            for failures_item_data in _failures:
                failures_item = OnboardingSessionRepairRoundFailuresItem.from_dict(
                    failures_item_data
                )

                failures.append(failures_item)

        passed_before = d.pop("passedBefore", UNSET)

        total = d.pop("total", UNSET)

        notes = d.pop("notes", UNSET)

        onboarding_session_repair_round = cls(
            round_=round_,
            at=at,
            failures=failures,
            passed_before=passed_before,
            total=total,
            notes=notes,
        )

        onboarding_session_repair_round.additional_properties = d
        return onboarding_session_repair_round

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
