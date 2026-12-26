from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_gateway_overview_response_interface import (
        GetGatewayOverviewResponseInterface,
    )
    from ..models.get_gateway_overview_response_standards_item import (
        GetGatewayOverviewResponseStandardsItem,
    )


T = TypeVar("T", bound="GetGatewayOverviewResponse")


@_attrs_define
class GetGatewayOverviewResponse:
    """
    Attributes:
        interfaces (list[GetGatewayOverviewResponseInterface] | Unset):
        standards (list[GetGatewayOverviewResponseStandardsItem] | Unset):
        reported_at (None | str | Unset):
        silent_since (datetime.datetime | None | Unset): When the gateway was last heard, while it is silent; null while
            it is heard.
    """

    interfaces: list[GetGatewayOverviewResponseInterface] | Unset = UNSET
    standards: list[GetGatewayOverviewResponseStandardsItem] | Unset = UNSET
    reported_at: None | str | Unset = UNSET
    silent_since: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        interfaces: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interfaces, Unset):
            interfaces = []
            for interfaces_item_data in self.interfaces:
                interfaces_item = interfaces_item_data.to_dict()
                interfaces.append(interfaces_item)

        standards: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.standards, Unset):
            standards = []
            for standards_item_data in self.standards:
                standards_item = standards_item_data.to_dict()
                standards.append(standards_item)

        reported_at: None | str | Unset
        if isinstance(self.reported_at, Unset):
            reported_at = UNSET
        else:
            reported_at = self.reported_at

        silent_since: None | str | Unset
        if isinstance(self.silent_since, Unset):
            silent_since = UNSET
        elif isinstance(self.silent_since, datetime.datetime):
            silent_since = self.silent_since.isoformat()
        else:
            silent_since = self.silent_since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if interfaces is not UNSET:
            field_dict["interfaces"] = interfaces
        if standards is not UNSET:
            field_dict["standards"] = standards
        if reported_at is not UNSET:
            field_dict["reportedAt"] = reported_at
        if silent_since is not UNSET:
            field_dict["silentSince"] = silent_since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_gateway_overview_response_interface import (
            GetGatewayOverviewResponseInterface,  # noqa: PLC0415
        )
        from ..models.get_gateway_overview_response_standards_item import (
            GetGatewayOverviewResponseStandardsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _interfaces = d.pop("interfaces", UNSET)
        interfaces: list[GetGatewayOverviewResponseInterface] | Unset = UNSET
        if _interfaces is not UNSET:
            interfaces = []
            for interfaces_item_data in _interfaces:
                interfaces_item = GetGatewayOverviewResponseInterface.from_dict(
                    interfaces_item_data
                )

                interfaces.append(interfaces_item)

        _standards = d.pop("standards", UNSET)
        standards: list[GetGatewayOverviewResponseStandardsItem] | Unset = UNSET
        if _standards is not UNSET:
            standards = []
            for standards_item_data in _standards:
                standards_item = GetGatewayOverviewResponseStandardsItem.from_dict(
                    standards_item_data
                )

                standards.append(standards_item)

        def _parse_reported_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reported_at = _parse_reported_at(d.pop("reportedAt", UNSET))

        def _parse_silent_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                silent_since_type_0 = datetime.datetime.fromisoformat(data)

                return silent_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        silent_since = _parse_silent_since(d.pop("silentSince", UNSET))

        get_gateway_overview_response = cls(
            interfaces=interfaces,
            standards=standards,
            reported_at=reported_at,
            silent_since=silent_since,
        )

        get_gateway_overview_response.additional_properties = d
        return get_gateway_overview_response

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
