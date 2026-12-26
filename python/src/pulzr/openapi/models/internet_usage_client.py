from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InternetUsageClient")


@_attrs_define
class InternetUsageClient:
    """
    Attributes:
        gateway_id (str | Unset):
        gateway_name (None | str | Unset):
        mac (str | Unset):
        name (None | str | Unset): The IP device it is, or its DHCP hostname.
        internet_bytes (int | Unset):
        cellular_bytes (int | Unset):
    """

    gateway_id: str | Unset = UNSET
    gateway_name: None | str | Unset = UNSET
    mac: str | Unset = UNSET
    name: None | str | Unset = UNSET
    internet_bytes: int | Unset = UNSET
    cellular_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        gateway_name: None | str | Unset
        if isinstance(self.gateway_name, Unset):
            gateway_name = UNSET
        else:
            gateway_name = self.gateway_name

        mac = self.mac

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        internet_bytes = self.internet_bytes

        cellular_bytes = self.cellular_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if gateway_name is not UNSET:
            field_dict["gatewayName"] = gateway_name
        if mac is not UNSET:
            field_dict["mac"] = mac
        if name is not UNSET:
            field_dict["name"] = name
        if internet_bytes is not UNSET:
            field_dict["internetBytes"] = internet_bytes
        if cellular_bytes is not UNSET:
            field_dict["cellularBytes"] = cellular_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        def _parse_gateway_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_name = _parse_gateway_name(d.pop("gatewayName", UNSET))

        mac = d.pop("mac", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        internet_bytes = d.pop("internetBytes", UNSET)

        cellular_bytes = d.pop("cellularBytes", UNSET)

        internet_usage_client = cls(
            gateway_id=gateway_id,
            gateway_name=gateway_name,
            mac=mac,
            name=name,
            internet_bytes=internet_bytes,
            cellular_bytes=cellular_bytes,
        )

        internet_usage_client.additional_properties = d
        return internet_usage_client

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
