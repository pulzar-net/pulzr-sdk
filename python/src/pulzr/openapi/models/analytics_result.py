from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.analytics_result_unit_type_0 import (
    AnalyticsResultUnitType0,
    check_analytics_result_unit_type_0,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analytics_result_category import AnalyticsResultCategory
    from ..models.analytics_result_matrix_item import AnalyticsResultMatrixItem
    from ..models.analytics_result_sery import AnalyticsResultSery
    from ..models.analytics_result_values import AnalyticsResultValues


T = TypeVar("T", bound="AnalyticsResult")


@_attrs_define
class AnalyticsResult:
    """
    Attributes:
        metric (str):
        description (str):
        unit (AnalyticsResultUnitType0 | None):
        series (list[AnalyticsResultSery] | Unset):
        values (AnalyticsResultValues | Unset): `parking` only: figures by name.
        categories (list[AnalyticsResultCategory] | Unset): `arrivalsByHour` and `stayLengths`: a value per category, in
            order.
        matrix (list[AnalyticsResultMatrixItem] | Unset): `occupancyByHour` only.
    """

    metric: str
    description: str
    unit: AnalyticsResultUnitType0 | None
    series: list[AnalyticsResultSery] | Unset = UNSET
    values: AnalyticsResultValues | Unset = UNSET
    categories: list[AnalyticsResultCategory] | Unset = UNSET
    matrix: list[AnalyticsResultMatrixItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        metric = self.metric

        description = self.description

        unit: None | str
        if isinstance(self.unit, str):
            unit = self.unit
        else:
            unit = self.unit

        series: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.series, Unset):
            series = []
            for series_item_data in self.series:
                series_item = series_item_data.to_dict()
                series.append(series_item)

        values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values.to_dict()

        categories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.categories, Unset):
            categories = []
            for categories_item_data in self.categories:
                categories_item = categories_item_data.to_dict()
                categories.append(categories_item)

        matrix: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.matrix, Unset):
            matrix = []
            for matrix_item_data in self.matrix:
                matrix_item = matrix_item_data.to_dict()
                matrix.append(matrix_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metric": metric,
                "description": description,
                "unit": unit,
            }
        )
        if series is not UNSET:
            field_dict["series"] = series
        if values is not UNSET:
            field_dict["values"] = values
        if categories is not UNSET:
            field_dict["categories"] = categories
        if matrix is not UNSET:
            field_dict["matrix"] = matrix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.analytics_result_category import AnalyticsResultCategory  # noqa: PLC0415
        from ..models.analytics_result_matrix_item import AnalyticsResultMatrixItem  # noqa: PLC0415
        from ..models.analytics_result_sery import AnalyticsResultSery  # noqa: PLC0415
        from ..models.analytics_result_values import AnalyticsResultValues  # noqa: PLC0415

        d = dict(src_dict)
        metric = d.pop("metric")

        description = d.pop("description")

        def _parse_unit(data: object) -> AnalyticsResultUnitType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unit_type_0 = check_analytics_result_unit_type_0(data)

                return unit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AnalyticsResultUnitType0 | None, data)

        unit = _parse_unit(d.pop("unit"))

        _series = d.pop("series", UNSET)
        series: list[AnalyticsResultSery] | Unset = UNSET
        if _series is not UNSET:
            series = []
            for series_item_data in _series:
                series_item = AnalyticsResultSery.from_dict(series_item_data)

                series.append(series_item)

        _values = d.pop("values", UNSET)
        values: AnalyticsResultValues | Unset
        if isinstance(_values, Unset):
            values = UNSET
        else:
            values = AnalyticsResultValues.from_dict(_values)

        _categories = d.pop("categories", UNSET)
        categories: list[AnalyticsResultCategory] | Unset = UNSET
        if _categories is not UNSET:
            categories = []
            for categories_item_data in _categories:
                categories_item = AnalyticsResultCategory.from_dict(
                    categories_item_data
                )

                categories.append(categories_item)

        _matrix = d.pop("matrix", UNSET)
        matrix: list[AnalyticsResultMatrixItem] | Unset = UNSET
        if _matrix is not UNSET:
            matrix = []
            for matrix_item_data in _matrix:
                matrix_item = AnalyticsResultMatrixItem.from_dict(matrix_item_data)

                matrix.append(matrix_item)

        analytics_result = cls(
            metric=metric,
            description=description,
            unit=unit,
            series=series,
            values=values,
            categories=categories,
            matrix=matrix,
        )

        analytics_result.additional_properties = d
        return analytics_result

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
