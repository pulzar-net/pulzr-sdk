from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_metrics_query_kind import (
    GetMetricsQueryKind,
    check_get_metrics_query_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetMetricsQuery")


@_attrs_define
class GetMetricsQuery:
    """
    Attributes:
        kind (GetMetricsQueryKind):
        id (str): The object's 16-digit lowercase hex EUI.
        metric (str):
        from_ (str | Unset): ISO 8601 or epoch seconds. Default 24 hours before `to`.
        to (str | Unset): ISO 8601 or epoch seconds. Default now.
        step (int | Unset): Whole seconds, at least 60, at most 1000 points in the range. Default fits about 400 points.
    """

    kind: GetMetricsQueryKind
    id: str
    metric: str
    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    step: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        id = self.id

        metric = self.metric

        from_ = self.from_

        to = self.to

        step = self.step

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "id": id,
                "metric": metric,
            }
        )
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if step is not UNSET:
            field_dict["step"] = step

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_get_metrics_query_kind(d.pop("kind"))

        id = d.pop("id")

        metric = d.pop("metric")

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        step = d.pop("step", UNSET)

        get_metrics_query = cls(
            kind=kind,
            id=id,
            metric=metric,
            from_=from_,
            to=to,
            step=step,
        )

        get_metrics_query.additional_properties = d
        return get_metrics_query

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
