from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_metrics_response_type import (
    GetMetricsResponseType,
    check_get_metrics_response_type,
)
from ..models.get_metrics_response_value import (
    GetMetricsResponseValue,
    check_get_metrics_response_value,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_metrics_response_point import GetMetricsResponsePoint


T = TypeVar("T", bound="GetMetricsResponse")


@_attrs_define
class GetMetricsResponse:
    """
    Attributes:
        kind (str):
        id (str):
        metric (str):
        type_ (GetMetricsResponseType):
        unit (str):
        step (int):
        points (list[GetMetricsResponsePoint]):
        base_unit (str | Unset):
        value (GetMetricsResponseValue | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
    """

    kind: str
    id: str
    metric: str
    type_: GetMetricsResponseType
    unit: str
    step: int
    points: list[GetMetricsResponsePoint]
    base_unit: str | Unset = UNSET
    value: GetMetricsResponseValue | Unset = UNSET
    from_: datetime.datetime | Unset = UNSET
    to: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        id = self.id

        metric = self.metric

        type_: str = self.type_

        unit = self.unit

        step = self.step

        points = []
        for points_item_data in self.points:
            points_item = points_item_data.to_dict()
            points.append(points_item)

        base_unit = self.base_unit

        value: str | Unset = UNSET
        if not isinstance(self.value, Unset):
            value = self.value

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "id": id,
                "metric": metric,
                "type": type_,
                "unit": unit,
                "step": step,
                "points": points,
            }
        )
        if base_unit is not UNSET:
            field_dict["baseUnit"] = base_unit
        if value is not UNSET:
            field_dict["value"] = value
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_metrics_response_point import GetMetricsResponsePoint  # noqa: PLC0415

        d = dict(src_dict)
        kind = d.pop("kind")

        id = d.pop("id")

        metric = d.pop("metric")

        type_ = check_get_metrics_response_type(d.pop("type"))

        unit = d.pop("unit")

        step = d.pop("step")

        points = []
        _points = d.pop("points")
        for points_item_data in _points:
            points_item = GetMetricsResponsePoint.from_dict(points_item_data)

            points.append(points_item)

        base_unit = d.pop("baseUnit", UNSET)

        _value = d.pop("value", UNSET)
        value: GetMetricsResponseValue | Unset
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = check_get_metrics_response_value(_value)

        _from_ = d.pop("from", UNSET)
        from_: datetime.datetime | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = datetime.datetime.fromisoformat(_from_)

        _to = d.pop("to", UNSET)
        to: datetime.datetime | Unset
        if isinstance(_to, Unset):
            to = UNSET
        else:
            to = datetime.datetime.fromisoformat(_to)

        get_metrics_response = cls(
            kind=kind,
            id=id,
            metric=metric,
            type_=type_,
            unit=unit,
            step=step,
            points=points,
            base_unit=base_unit,
            value=value,
            from_=from_,
            to=to,
        )

        get_metrics_response.additional_properties = d
        return get_metrics_response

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
