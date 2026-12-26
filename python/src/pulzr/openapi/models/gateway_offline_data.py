from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.event_gateway import EventGateway


T = TypeVar("T", bound="GatewayOfflineData")


@_attrs_define
class GatewayOfflineData:
    """
    Attributes:
        gateway (EventGateway):
        since (datetime.datetime): When it went silent.
    """

    gateway: EventGateway
    since: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway = self.gateway.to_dict()

        since = self.since.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gateway": gateway,
                "since": since,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_gateway import EventGateway  # noqa: PLC0415

        d = dict(src_dict)
        gateway = EventGateway.from_dict(d.pop("gateway"))

        since = datetime.datetime.fromisoformat(d.pop("since"))

        gateway_offline_data = cls(
            gateway=gateway,
            since=since,
        )

        gateway_offline_data.additional_properties = d
        return gateway_offline_data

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
