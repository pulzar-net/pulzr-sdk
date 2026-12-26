from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetTopologyQuery")


@_attrs_define
class GetTopologyQuery:
    """
    Attributes:
        gateway (str | Unset): Everything that reaches this gateway, walking down through relays and routers.
        device (str | Unset): The device's way to the cloud, every gateway that heard it included.
        bbox (str | Unset): west,south,east,north in degrees. Edges touching a gateway or a placed device in the box.
        at (datetime.datetime | Unset): The topology as it stood at this moment, within the change log's last 90 days.
            Today's edges with every later change undone.
    """

    gateway: str | Unset = UNSET
    device: str | Unset = UNSET
    bbox: str | Unset = UNSET
    at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway = self.gateway

        device = self.device

        bbox = self.bbox

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if device is not UNSET:
            field_dict["device"] = device
        if bbox is not UNSET:
            field_dict["bbox"] = bbox
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway = d.pop("gateway", UNSET)

        device = d.pop("device", UNSET)

        bbox = d.pop("bbox", UNSET)

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at, Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)

        get_topology_query = cls(
            gateway=gateway,
            device=device,
            bbox=bbox,
            at=at,
        )

        get_topology_query.additional_properties = d
        return get_topology_query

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
