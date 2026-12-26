from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.event_gateway import EventGateway


T = TypeVar("T", bound="GatewayTunnelKeyChangedData")


@_attrs_define
class GatewayTunnelKeyChangedData:
    """
    Attributes:
        gateway (EventGateway):
        previous_address (str):
        address (str):
        address_kept (bool): False when the old key's tunnel was down, so the gateway was given a new address.
    """

    gateway: EventGateway
    previous_address: str
    address: str
    address_kept: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway = self.gateway.to_dict()

        previous_address = self.previous_address

        address = self.address

        address_kept = self.address_kept

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gateway": gateway,
                "previousAddress": previous_address,
                "address": address,
                "addressKept": address_kept,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_gateway import EventGateway  # noqa: PLC0415

        d = dict(src_dict)
        gateway = EventGateway.from_dict(d.pop("gateway"))

        previous_address = d.pop("previousAddress")

        address = d.pop("address")

        address_kept = d.pop("addressKept")

        gateway_tunnel_key_changed_data = cls(
            gateway=gateway,
            previous_address=previous_address,
            address=address,
            address_kept=address_kept,
        )

        gateway_tunnel_key_changed_data.additional_properties = d
        return gateway_tunnel_key_changed_data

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
