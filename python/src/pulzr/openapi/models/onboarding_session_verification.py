from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_session_verification_replay import (
        OnboardingSessionVerificationReplay,
    )
    from ..models.onboarding_session_verification_vectors_item import (
        OnboardingSessionVerificationVectorsItem,
    )


T = TypeVar("T", bound="OnboardingSessionVerification")


@_attrs_define
class OnboardingSessionVerification:
    """
    Attributes:
        vectors (list[OnboardingSessionVerificationVectorsItem] | Unset): Each vector's sandbox result.
        passed (int | Unset):
        total (int | Unset):
        replay (None | OnboardingSessionVerificationReplay | Unset): The decoder over real frames this organization
            already received from the model.
        at (datetime.datetime | Unset):
    """

    vectors: list[OnboardingSessionVerificationVectorsItem] | Unset = UNSET
    passed: int | Unset = UNSET
    total: int | Unset = UNSET
    replay: None | OnboardingSessionVerificationReplay | Unset = UNSET
    at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.onboarding_session_verification_replay import (
            OnboardingSessionVerificationReplay,  # noqa: PLC0415
        )

        vectors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.vectors, Unset):
            vectors = []
            for vectors_item_data in self.vectors:
                vectors_item = vectors_item_data.to_dict()
                vectors.append(vectors_item)

        passed = self.passed

        total = self.total

        replay: dict[str, Any] | None | Unset
        if isinstance(self.replay, Unset):
            replay = UNSET
        elif isinstance(self.replay, OnboardingSessionVerificationReplay):
            replay = self.replay.to_dict()
        else:
            replay = self.replay

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if vectors is not UNSET:
            field_dict["vectors"] = vectors
        if passed is not UNSET:
            field_dict["passed"] = passed
        if total is not UNSET:
            field_dict["total"] = total
        if replay is not UNSET:
            field_dict["replay"] = replay
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_session_verification_replay import (
            OnboardingSessionVerificationReplay,  # noqa: PLC0415
        )
        from ..models.onboarding_session_verification_vectors_item import (
            OnboardingSessionVerificationVectorsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _vectors = d.pop("vectors", UNSET)
        vectors: list[OnboardingSessionVerificationVectorsItem] | Unset = UNSET
        if _vectors is not UNSET:
            vectors = []
            for vectors_item_data in _vectors:
                vectors_item = OnboardingSessionVerificationVectorsItem.from_dict(
                    vectors_item_data
                )

                vectors.append(vectors_item)

        passed = d.pop("passed", UNSET)

        total = d.pop("total", UNSET)

        def _parse_replay(
            data: object,
        ) -> None | OnboardingSessionVerificationReplay | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                replay_type_0 = OnboardingSessionVerificationReplay.from_dict(data)

                return replay_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingSessionVerificationReplay | Unset, data)

        replay = _parse_replay(d.pop("replay", UNSET))

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        onboarding_session_verification = cls(
            vectors=vectors,
            passed=passed,
            total=total,
            replay=replay,
            at=at,
        )

        onboarding_session_verification.additional_properties = d
        return onboarding_session_verification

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
