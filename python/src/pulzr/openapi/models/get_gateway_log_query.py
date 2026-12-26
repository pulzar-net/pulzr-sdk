from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_gateway_log_query_level import (
    GetGatewayLogQueryLevel,
    check_get_gateway_log_query_level,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGatewayLogQuery")


@_attrs_define
class GetGatewayLogQuery:
    """
    Attributes:
        source (str | Unset): One or more of firmware, command, connection, tunnel, config, syslog, system, comma-
            separated.
        level (GetGatewayLogQueryLevel | Unset): This severity and worse (emerg, alert, crit, err, warning, notice,
            info, debug).
        q (str | Unset): Text the line or its program contains.
        since (datetime.datetime | Unset):
        before (str | Unset): The `next` of the previous page.
        limit (int | Unset):  Default: 200.
    """

    source: str | Unset = UNSET
    level: GetGatewayLogQueryLevel | Unset = UNSET
    q: str | Unset = UNSET
    since: datetime.datetime | Unset = UNSET
    before: str | Unset = UNSET
    limit: int | Unset = 200
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        level: str | Unset = UNSET
        if not isinstance(self.level, Unset):
            level = self.level

        q = self.q

        since: str | Unset = UNSET
        if not isinstance(self.since, Unset):
            since = self.since.isoformat()

        before = self.before

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if level is not UNSET:
            field_dict["level"] = level
        if q is not UNSET:
            field_dict["q"] = q
        if since is not UNSET:
            field_dict["since"] = since
        if before is not UNSET:
            field_dict["before"] = before
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = d.pop("source", UNSET)

        _level = d.pop("level", UNSET)
        level: GetGatewayLogQueryLevel | Unset
        if isinstance(_level, Unset):
            level = UNSET
        else:
            level = check_get_gateway_log_query_level(_level)

        q = d.pop("q", UNSET)

        _since = d.pop("since", UNSET)
        since: datetime.datetime | Unset
        if isinstance(_since, Unset):
            since = UNSET
        else:
            since = datetime.datetime.fromisoformat(_since)

        before = d.pop("before", UNSET)

        limit = d.pop("limit", UNSET)

        get_gateway_log_query = cls(
            source=source,
            level=level,
            q=q,
            since=since,
            before=before,
            limit=limit,
        )

        get_gateway_log_query.additional_properties = d
        return get_gateway_log_query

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
