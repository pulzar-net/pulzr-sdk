from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.generated_query_query_from import (
    GeneratedQueryQueryFrom,
    check_generated_query_query_from,
)
from ..models.generated_query_query_limit import (
    GeneratedQueryQueryLimit,
    check_generated_query_query_limit,
)
from ..models.generated_query_query_order_by import (
    GeneratedQueryQueryOrderBy,
    check_generated_query_query_order_by,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.uplink_filter import UplinkFilter


T = TypeVar("T", bound="GeneratedQueryQuery")


@_attrs_define
class GeneratedQueryQuery:
    """
    Attributes:
        select (list[str] | Unset):
        filters (list[UplinkFilter] | Unset):
        devices (list[str] | Unset):
        from_ (GeneratedQueryQueryFrom | Unset):
        limit (GeneratedQueryQueryLimit | Unset):
        order_by (GeneratedQueryQueryOrderBy | Unset):
    """

    select: list[str] | Unset = UNSET
    filters: list[UplinkFilter] | Unset = UNSET
    devices: list[str] | Unset = UNSET
    from_: GeneratedQueryQueryFrom | Unset = UNSET
    limit: GeneratedQueryQueryLimit | Unset = UNSET
    order_by: GeneratedQueryQueryOrderBy | Unset = UNSET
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

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_

        limit: int | Unset = UNSET
        if not isinstance(self.limit, Unset):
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
        if from_ is not UNSET:
            field_dict["from"] = from_
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_by is not UNSET:
            field_dict["orderBy"] = order_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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

        _from_ = d.pop("from", UNSET)
        from_: GeneratedQueryQueryFrom | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = check_generated_query_query_from(_from_)

        _limit = d.pop("limit", UNSET)
        limit: GeneratedQueryQueryLimit | Unset
        if isinstance(_limit, Unset):
            limit = UNSET
        else:
            limit = check_generated_query_query_limit(_limit)

        _order_by = d.pop("orderBy", UNSET)
        order_by: GeneratedQueryQueryOrderBy | Unset
        if isinstance(_order_by, Unset):
            order_by = UNSET
        else:
            order_by = check_generated_query_query_order_by(_order_by)

        generated_query_query = cls(
            select=select,
            filters=filters,
            devices=devices,
            from_=from_,
            limit=limit,
            order_by=order_by,
        )

        generated_query_query.additional_properties = d
        return generated_query_query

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
