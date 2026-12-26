from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.explore_request_order_by import (
    ExploreRequestOrderBy,
    check_explore_request_order_by,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.time_range import TimeRange
    from ..models.uplink_filter import UplinkFilter


T = TypeVar("T", bound="ExploreRequest")


@_attrs_define
class ExploreRequest:
    """
    Attributes:
        select (list[str] | Unset): Decoded fields; empty for all.
        filters (list[UplinkFilter] | Unset):
        devices (list[str] | Unset):
        application_id (UUID | Unset):
        time_range (TimeRange | Unset): `now`, `now-<n><s|m|h|d>` or ISO-8601. Default the last 24 h. Trimmed to the
            org's retention.
        limit (int | Unset):  Default: 500.
        order_by (ExploreRequestOrderBy | Unset):  Default: 'newest'.
    """

    select: list[str] | Unset = UNSET
    filters: list[UplinkFilter] | Unset = UNSET
    devices: list[str] | Unset = UNSET
    application_id: UUID | Unset = UNSET
    time_range: TimeRange | Unset = UNSET
    limit: int | Unset = 500
    order_by: ExploreRequestOrderBy | Unset = "newest"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        select: list[str] | Unset = UNSET
        if not isinstance(self.select, Unset):
            select = self.select

        filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = []
            for filters_item_data in self.filters:
                filters_item = filters_item_data.to_dict()
                filters.append(filters_item)

        devices: list[str] | Unset = UNSET
        if not isinstance(self.devices, Unset):
            devices = self.devices

        application_id: str | Unset = UNSET
        if not isinstance(self.application_id, Unset):
            application_id = str(self.application_id)

        time_range: dict[str, Any] | Unset = UNSET
        if not isinstance(self.time_range, Unset):
            time_range = self.time_range.to_dict()

        limit = self.limit

        order_by: str | Unset = UNSET
        if not isinstance(self.order_by, Unset):
            order_by = self.order_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if select is not UNSET:
            field_dict["select"] = select
        if filters is not UNSET:
            field_dict["filters"] = filters
        if devices is not UNSET:
            field_dict["devices"] = devices
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if time_range is not UNSET:
            field_dict["timeRange"] = time_range
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_by is not UNSET:
            field_dict["orderBy"] = order_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.time_range import TimeRange  # noqa: PLC0415
        from ..models.uplink_filter import UplinkFilter  # noqa: PLC0415

        d = dict(src_dict)
        select = cast(list[str], d.pop("select", UNSET))

        _filters = d.pop("filters", UNSET)
        filters: list[UplinkFilter] | Unset = UNSET
        if _filters is not UNSET:
            filters = []
            for filters_item_data in _filters:
                filters_item = UplinkFilter.from_dict(filters_item_data)

                filters.append(filters_item)

        devices = cast(list[str], d.pop("devices", UNSET))

        _application_id = d.pop("applicationId", UNSET)
        application_id: UUID | Unset
        if isinstance(_application_id, Unset):
            application_id = UNSET
        else:
            application_id = UUID(_application_id)

        _time_range = d.pop("timeRange", UNSET)
        time_range: TimeRange | Unset
        if isinstance(_time_range, Unset):
            time_range = UNSET
        else:
            time_range = TimeRange.from_dict(_time_range)

        limit = d.pop("limit", UNSET)

        _order_by = d.pop("orderBy", UNSET)
        order_by: ExploreRequestOrderBy | Unset
        if isinstance(_order_by, Unset):
            order_by = UNSET
        else:
            order_by = check_explore_request_order_by(_order_by)

        explore_request = cls(
            select=select,
            filters=filters,
            devices=devices,
            application_id=application_id,
            time_range=time_range,
            limit=limit,
            order_by=order_by,
        )

        explore_request.additional_properties = d
        return explore_request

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
