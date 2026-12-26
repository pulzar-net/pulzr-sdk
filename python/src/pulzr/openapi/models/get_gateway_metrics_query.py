from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_gateway_metrics_query_aggregation import (
    GetGatewayMetricsQueryAggregation,
    check_get_gateway_metrics_query_aggregation,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGatewayMetricsQuery")


@_attrs_define
class GetGatewayMetricsQuery:
    """
    Attributes:
        hours (int | Unset):  Default: 24.
        aggregation (GetGatewayMetricsQueryAggregation | Unset): Default `HOUR` up to 168 hours, else `DAY`. Anything
            else is ignored.
    """

    hours: int | Unset = 24
    aggregation: GetGatewayMetricsQueryAggregation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hours = self.hours

        aggregation: str | Unset = UNSET
        if not isinstance(self.aggregation, Unset):
            aggregation = self.aggregation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hours is not UNSET:
            field_dict["hours"] = hours
        if aggregation is not UNSET:
            field_dict["aggregation"] = aggregation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hours = d.pop("hours", UNSET)

        _aggregation = d.pop("aggregation", UNSET)
        aggregation: GetGatewayMetricsQueryAggregation | Unset
        if isinstance(_aggregation, Unset):
            aggregation = UNSET
        else:
            aggregation = check_get_gateway_metrics_query_aggregation(_aggregation)

        get_gateway_metrics_query = cls(
            hours=hours,
            aggregation=aggregation,
        )

        get_gateway_metrics_query.additional_properties = d
        return get_gateway_metrics_query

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
