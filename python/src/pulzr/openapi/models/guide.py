from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.guide_goals_item import GuideGoalsItem, check_guide_goals_item

if TYPE_CHECKING:
    from ..models.step import Step


T = TypeVar("T", bound="Guide")


@_attrs_define
class Guide:
    """
    Attributes:
        goals (list[GuideGoalsItem]): What this person said they will connect.
        tours (list[str]): The console tours this person finished.
        skipped (list[str]): Steps this person set aside, or called done where nothing on record can.
        closed (bool): Whether this person closed setup.
        steps (list[Step]):
    """

    goals: list[GuideGoalsItem]
    tours: list[str]
    skipped: list[str]
    closed: bool
    steps: list[Step]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        goals = []
        for goals_item_data in self.goals:
            goals_item: str = goals_item_data
            goals.append(goals_item)

        tours = self.tours

        skipped = self.skipped

        closed = self.closed

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "goals": goals,
                "tours": tours,
                "skipped": skipped,
                "closed": closed,
                "steps": steps,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.step import Step  # noqa: PLC0415

        d = dict(src_dict)
        goals = []
        _goals = d.pop("goals")
        for goals_item_data in _goals:
            goals_item = check_guide_goals_item(goals_item_data)

            goals.append(goals_item)

        tours = cast(list[str], d.pop("tours"))

        skipped = cast(list[str], d.pop("skipped"))

        closed = d.pop("closed")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = Step.from_dict(steps_item_data)

            steps.append(steps_item)

        guide = cls(
            goals=goals,
            tours=tours,
            skipped=skipped,
            closed=closed,
            steps=steps,
        )

        guide.additional_properties = d
        return guide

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
