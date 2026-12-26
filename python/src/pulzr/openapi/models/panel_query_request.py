from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.panel_query_request_query import PanelQueryRequestQuery
    from ..models.time_range import TimeRange


T = TypeVar("T", bound="PanelQueryRequest")


@_attrs_define
class PanelQueryRequest:
    """
    Attributes:
        query (PanelQueryRequestQuery): `field` or `fields`.
        time_range (TimeRange | Unset): `now`, `now-<n><s|m|h|d>` or ISO-8601. Default the last 24 h. Trimmed to the
            org's retention.
        latest (bool | Unset): Also answer each series' current value, when it was read, and since when it has held.
    """

    query: PanelQueryRequestQuery
    time_range: TimeRange | Unset = UNSET
    latest: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query = self.query.to_dict()

        time_range: dict[str, Any] | Unset = UNSET
        if not isinstance(self.time_range, Unset):
            time_range = self.time_range.to_dict()

        latest = self.latest

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "query": query,
            }
        )
        if time_range is not UNSET:
            field_dict["timeRange"] = time_range
        if latest is not UNSET:
            field_dict["latest"] = latest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.panel_query_request_query import PanelQueryRequestQuery  # noqa: PLC0415
        from ..models.time_range import TimeRange  # noqa: PLC0415

        d = dict(src_dict)
        query = PanelQueryRequestQuery.from_dict(d.pop("query"))

        _time_range = d.pop("timeRange", UNSET)
        time_range: TimeRange | Unset
        if isinstance(_time_range, Unset):
            time_range = UNSET
        else:
            time_range = TimeRange.from_dict(_time_range)

        latest = d.pop("latest", UNSET)

        panel_query_request = cls(
            query=query,
            time_range=time_range,
            latest=latest,
        )

        panel_query_request.additional_properties = d
        return panel_query_request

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
