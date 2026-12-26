from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="OccupancyRule")


@_attrs_define
class OccupancyRule:
    """Which decoded field means occupied. Either `equals`, or the `occupied`/`vacant` lists; a value in neither list is
    unknown.

        Attributes:
            field (str):
            equals (float | Unset):
            occupied (list[float] | Unset):
            vacant (list[float] | Unset):
    """

    field: str
    equals: float | Unset = UNSET
    occupied: list[float] | Unset = UNSET
    vacant: list[float] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        equals = self.equals

        occupied: list[float] | Unset = UNSET
        if not isinstance(self.occupied, Unset):
            occupied = self.occupied

        vacant: list[float] | Unset = UNSET
        if not isinstance(self.vacant, Unset):
            vacant = self.vacant

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "field": field,
            }
        )
        if equals is not UNSET:
            field_dict["equals"] = equals
        if occupied is not UNSET:
            field_dict["occupied"] = occupied
        if vacant is not UNSET:
            field_dict["vacant"] = vacant

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = d.pop("field")

        equals = d.pop("equals", UNSET)

        occupied = cast(list[float], d.pop("occupied", UNSET))

        vacant = cast(list[float], d.pop("vacant", UNSET))

        occupancy_rule = cls(
            field=field,
            equals=equals,
            occupied=occupied,
            vacant=vacant,
        )

        return occupancy_rule
