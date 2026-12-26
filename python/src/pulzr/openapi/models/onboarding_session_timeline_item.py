from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.onboarding_session_timeline_item_detail import (
        OnboardingSessionTimelineItemDetail,
    )


T = TypeVar("T", bound="OnboardingSessionTimelineItem")


@_attrs_define
class OnboardingSessionTimelineItem:
    """
    Attributes:
        step (str):
        status (str):
        at (datetime.datetime):
        detail (OnboardingSessionTimelineItemDetail):
    """

    step: str
    status: str
    at: datetime.datetime
    detail: OnboardingSessionTimelineItemDetail
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        step = self.step

        status = self.status

        at = self.at.isoformat()

        detail = self.detail.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "step": step,
                "status": status,
                "at": at,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_session_timeline_item_detail import (
            OnboardingSessionTimelineItemDetail,  # noqa: PLC0415
        )

        d = dict(src_dict)
        step = d.pop("step")

        status = d.pop("status")

        at = datetime.datetime.fromisoformat(d.pop("at"))

        detail = OnboardingSessionTimelineItemDetail.from_dict(d.pop("detail"))

        onboarding_session_timeline_item = cls(
            step=step,
            status=status,
            at=at,
            detail=detail,
        )

        onboarding_session_timeline_item.additional_properties = d
        return onboarding_session_timeline_item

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
