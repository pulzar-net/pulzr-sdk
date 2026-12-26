from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gateway_path_changed_data_path import (
    GatewayPathChangedDataPath,
    check_gateway_path_changed_data_path,
)
from ..models.gateway_path_changed_data_state import (
    GatewayPathChangedDataState,
    check_gateway_path_changed_data_state,
)

T = TypeVar("T", bound="GatewayPathChangedData")


@_attrs_define
class GatewayPathChangedData:
    """A way the platform reaches a gateway went down or came back. `gateway` is the gateway id.

    Attributes:
        gateway (str):
        path (GatewayPathChangedDataPath):
        state (GatewayPathChangedDataState):
        since (datetime.datetime):
    """

    gateway: str
    path: GatewayPathChangedDataPath
    state: GatewayPathChangedDataState
    since: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway = self.gateway

        path: str = self.path

        state: str = self.state

        since = self.since.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gateway": gateway,
                "path": path,
                "state": state,
                "since": since,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway = d.pop("gateway")

        path = check_gateway_path_changed_data_path(d.pop("path"))

        state = check_gateway_path_changed_data_state(d.pop("state"))

        since = datetime.datetime.fromisoformat(d.pop("since"))

        gateway_path_changed_data = cls(
            gateway=gateway,
            path=path,
            state=state,
            since=since,
        )

        gateway_path_changed_data.additional_properties = d
        return gateway_path_changed_data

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
