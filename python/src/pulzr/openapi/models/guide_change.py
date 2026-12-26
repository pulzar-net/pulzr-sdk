from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.guide_change_goals_item import (
    GuideChangeGoalsItem,
    check_guide_change_goals_item,
)
from ..models.guide_change_skipped_item import (
    GuideChangeSkippedItem,
    check_guide_change_skipped_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GuideChange")


@_attrs_define
class GuideChange:
    """
    Attributes:
        goals (list[GuideChangeGoalsItem] | Unset):
        tours (list[str] | Unset):
        skipped (list[GuideChangeSkippedItem] | Unset):
        closed (bool | Unset):
    """

    goals: list[GuideChangeGoalsItem] | Unset = UNSET
    tours: list[str] | Unset = UNSET
    skipped: list[GuideChangeSkippedItem] | Unset = UNSET
    closed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        goals: list[str] | Unset = UNSET
        if not isinstance(self.goals, Unset):
            goals = []
            for goals_item_data in self.goals:
                goals_item: str = goals_item_data
                goals.append(goals_item)

        tours: list[str] | Unset = UNSET
        if not isinstance(self.tours, Unset):
            tours = self.tours

        skipped: list[str] | Unset = UNSET
        if not isinstance(self.skipped, Unset):
            skipped = []
            for skipped_item_data in self.skipped:
                skipped_item: str = skipped_item_data
                skipped.append(skipped_item)

        closed = self.closed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if goals is not UNSET:
            field_dict["goals"] = goals
        if tours is not UNSET:
            field_dict["tours"] = tours
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if closed is not UNSET:
            field_dict["closed"] = closed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _goals = d.pop("goals", UNSET)
        goals: list[GuideChangeGoalsItem] | Unset = UNSET
        if _goals is not UNSET:
            goals = []
            for goals_item_data in _goals:
                goals_item = check_guide_change_goals_item(goals_item_data)

                goals.append(goals_item)

        tours = cast(list[str], d.pop("tours", UNSET))

        _skipped = d.pop("skipped", UNSET)
        skipped: list[GuideChangeSkippedItem] | Unset = UNSET
        if _skipped is not UNSET:
            skipped = []
            for skipped_item_data in _skipped:
                skipped_item = check_guide_change_skipped_item(skipped_item_data)

                skipped.append(skipped_item)

        closed = d.pop("closed", UNSET)

        guide_change = cls(
            goals=goals,
            tours=tours,
            skipped=skipped,
            closed=closed,
        )

        guide_change.additional_properties = d
        return guide_change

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
