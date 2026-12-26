from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListPacketsQuery")


@_attrs_define
class ListPacketsQuery:
    """
    Attributes:
        limit (int | Unset):  Default: 200.
        gateway_id (str | Unset):
        dev_eui (str | Unset):
    """

    limit: int | Unset = 200
    gateway_id: str | Unset = UNSET
    dev_eui: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        gateway_id = self.gateway_id

        dev_eui = self.dev_eui

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if limit is not UNSET:
            field_dict["limit"] = limit
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit", UNSET)

        gateway_id = d.pop("gatewayId", UNSET)

        dev_eui = d.pop("devEui", UNSET)

        list_packets_query = cls(
            limit=limit,
            gateway_id=gateway_id,
            dev_eui=dev_eui,
        )

        list_packets_query.additional_properties = d
        return list_packets_query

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
