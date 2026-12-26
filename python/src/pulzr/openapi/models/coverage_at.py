from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.coverage_at_grade_type_0 import (
    CoverageAtGradeType0,
    check_coverage_at_grade_type_0,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coverage_signal import CoverageSignal


T = TypeVar("T", bound="CoverageAt")


@_attrs_define
class CoverageAt:
    """
    Attributes:
        latitude (float | Unset):
        longitude (float | Unset):
        cell (str | Unset):
        resolution (int | Unset):
        heard (bool | Unset):
        grade (CoverageAtGradeType0 | None | Unset):
        best (CoverageSignal | None | Unset):
        gateways (list[CoverageSignal] | Unset):
    """

    latitude: float | Unset = UNSET
    longitude: float | Unset = UNSET
    cell: str | Unset = UNSET
    resolution: int | Unset = UNSET
    heard: bool | Unset = UNSET
    grade: CoverageAtGradeType0 | None | Unset = UNSET
    best: CoverageSignal | None | Unset = UNSET
    gateways: list[CoverageSignal] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.coverage_signal import CoverageSignal  # noqa: PLC0415

        latitude = self.latitude

        longitude = self.longitude

        cell = self.cell

        resolution = self.resolution

        heard = self.heard

        grade: None | str | Unset
        if isinstance(self.grade, Unset):
            grade = UNSET
        elif isinstance(self.grade, str):
            grade = self.grade
        else:
            grade = self.grade

        best: dict[str, Any] | None | Unset
        if isinstance(self.best, Unset):
            best = UNSET
        elif isinstance(self.best, CoverageSignal):
            best = self.best.to_dict()
        else:
            best = self.best

        gateways: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = []
            for gateways_item_data in self.gateways:
                gateways_item = gateways_item_data.to_dict()
                gateways.append(gateways_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if cell is not UNSET:
            field_dict["cell"] = cell
        if resolution is not UNSET:
            field_dict["resolution"] = resolution
        if heard is not UNSET:
            field_dict["heard"] = heard
        if grade is not UNSET:
            field_dict["grade"] = grade
        if best is not UNSET:
            field_dict["best"] = best
        if gateways is not UNSET:
            field_dict["gateways"] = gateways

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coverage_signal import CoverageSignal  # noqa: PLC0415

        d = dict(src_dict)
        latitude = d.pop("latitude", UNSET)

        longitude = d.pop("longitude", UNSET)

        cell = d.pop("cell", UNSET)

        resolution = d.pop("resolution", UNSET)

        heard = d.pop("heard", UNSET)

        def _parse_grade(data: object) -> CoverageAtGradeType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                grade_type_0 = check_coverage_at_grade_type_0(data)

                return grade_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CoverageAtGradeType0 | None | Unset, data)

        grade = _parse_grade(d.pop("grade", UNSET))

        def _parse_best(data: object) -> CoverageSignal | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                best_type_0 = CoverageSignal.from_dict(data)

                return best_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CoverageSignal | None | Unset, data)

        best = _parse_best(d.pop("best", UNSET))

        _gateways = d.pop("gateways", UNSET)
        gateways: list[CoverageSignal] | Unset = UNSET
        if _gateways is not UNSET:
            gateways = []
            for gateways_item_data in _gateways:
                gateways_item = CoverageSignal.from_dict(gateways_item_data)

                gateways.append(gateways_item)

        coverage_at = cls(
            latitude=latitude,
            longitude=longitude,
            cell=cell,
            resolution=resolution,
            heard=heard,
            grade=grade,
            best=best,
            gateways=gateways,
        )

        coverage_at.additional_properties = d
        return coverage_at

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
