from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gateway_log_line_level import (
    GatewayLogLineLevel,
    check_gateway_log_line_level,
)
from ..models.gateway_log_line_source import (
    GatewayLogLineSource,
    check_gateway_log_line_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_log_line_detail_type_0 import GatewayLogLineDetailType0


T = TypeVar("T", bound="GatewayLogLine")


@_attrs_define
class GatewayLogLine:
    """
    Attributes:
        id (str | Unset):
        at (datetime.datetime | Unset):
        gateway_id (str | Unset):
        source (GatewayLogLineSource | Unset):
        level (GatewayLogLineLevel | Unset):
        tag (None | str | Unset): The program that wrote a syslog line.
        message (str | Unset):
        detail (GatewayLogLineDetailType0 | None | Unset):
    """

    id: str | Unset = UNSET
    at: datetime.datetime | Unset = UNSET
    gateway_id: str | Unset = UNSET
    source: GatewayLogLineSource | Unset = UNSET
    level: GatewayLogLineLevel | Unset = UNSET
    tag: None | str | Unset = UNSET
    message: str | Unset = UNSET
    detail: GatewayLogLineDetailType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gateway_log_line_detail_type_0 import GatewayLogLineDetailType0  # noqa: PLC0415

        id = self.id

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        gateway_id = self.gateway_id

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        level: str | Unset = UNSET
        if not isinstance(self.level, Unset):
            level = self.level

        tag: None | str | Unset
        if isinstance(self.tag, Unset):
            tag = UNSET
        else:
            tag = self.tag

        message = self.message

        detail: dict[str, Any] | None | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        elif isinstance(self.detail, GatewayLogLineDetailType0):
            detail = self.detail.to_dict()
        else:
            detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if at is not UNSET:
            field_dict["at"] = at
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if source is not UNSET:
            field_dict["source"] = source
        if level is not UNSET:
            field_dict["level"] = level
        if tag is not UNSET:
            field_dict["tag"] = tag
        if message is not UNSET:
            field_dict["message"] = message
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_log_line_detail_type_0 import GatewayLogLineDetailType0  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        gateway_id = d.pop("gatewayId", UNSET)

        _source = d.pop("source", UNSET)
        source: GatewayLogLineSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_gateway_log_line_source(_source)

        _level = d.pop("level", UNSET)
        level: GatewayLogLineLevel | Unset
        if isinstance(_level, Unset):
            level = UNSET
        else:
            level = check_gateway_log_line_level(_level)

        def _parse_tag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag = _parse_tag(d.pop("tag", UNSET))

        message = d.pop("message", UNSET)

        def _parse_detail(data: object) -> GatewayLogLineDetailType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                detail_type_0 = GatewayLogLineDetailType0.from_dict(data)

                return detail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayLogLineDetailType0 | None | Unset, data)

        detail = _parse_detail(d.pop("detail", UNSET))

        gateway_log_line = cls(
            id=id,
            at=at,
            gateway_id=gateway_id,
            source=source,
            level=level,
            tag=tag,
            message=message,
            detail=detail,
        )

        gateway_log_line.additional_properties = d
        return gateway_log_line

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
