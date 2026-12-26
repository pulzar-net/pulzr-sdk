from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_session_verification_replay_results_item import (
        OnboardingSessionVerificationReplayResultsItem,
    )


T = TypeVar("T", bound="OnboardingSessionVerificationReplay")


@_attrs_define
class OnboardingSessionVerificationReplay:
    """The decoder over real frames this organization already received from the model.

    Attributes:
        frames (int | Unset):
        decoded (int | Unset):
        declined (int | Unset):
        crashed (int | Unset):
        results (list[OnboardingSessionVerificationReplayResultsItem] | Unset):
    """

    frames: int | Unset = UNSET
    decoded: int | Unset = UNSET
    declined: int | Unset = UNSET
    crashed: int | Unset = UNSET
    results: list[OnboardingSessionVerificationReplayResultsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        frames = self.frames

        decoded = self.decoded

        declined = self.declined

        crashed = self.crashed

        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if frames is not UNSET:
            field_dict["frames"] = frames
        if decoded is not UNSET:
            field_dict["decoded"] = decoded
        if declined is not UNSET:
            field_dict["declined"] = declined
        if crashed is not UNSET:
            field_dict["crashed"] = crashed
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_session_verification_replay_results_item import (
            OnboardingSessionVerificationReplayResultsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        frames = d.pop("frames", UNSET)

        decoded = d.pop("decoded", UNSET)

        declined = d.pop("declined", UNSET)

        crashed = d.pop("crashed", UNSET)

        _results = d.pop("results", UNSET)
        results: list[OnboardingSessionVerificationReplayResultsItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = OnboardingSessionVerificationReplayResultsItem.from_dict(
                    results_item_data
                )

                results.append(results_item)

        onboarding_session_verification_replay = cls(
            frames=frames,
            decoded=decoded,
            declined=declined,
            crashed=crashed,
            results=results,
        )

        onboarding_session_verification_replay.additional_properties = d
        return onboarding_session_verification_replay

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
