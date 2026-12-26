from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_vpn_response_gateway import GetVpnResponseGateway
    from ..models.vpn_device import VpnDevice
    from ..models.vpn_network import VpnNetwork


T = TypeVar("T", bound="GetVpnResponse")


@_attrs_define
class GetVpnResponse:
    """
    Attributes:
        network (VpnNetwork):
        devices (list[VpnDevice]):
        gateways (list[GetVpnResponseGateway] | Unset): The org's gateways with a tunnel, by name and tunnel address.
    """

    network: VpnNetwork
    devices: list[VpnDevice]
    gateways: list[GetVpnResponseGateway] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network = self.network.to_dict()

        devices = []
        for devices_item_data in self.devices:
            devices_item = devices_item_data.to_dict()
            devices.append(devices_item)

        gateways: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.gateways, Unset):
            gateways = []
            for gateways_item_data in self.gateways:
                gateways_item = gateways_item_data.to_dict()
                gateways.append(gateways_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "network": network,
                "devices": devices,
            }
        )
        if gateways is not UNSET:
            field_dict["gateways"] = gateways

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_vpn_response_gateway import GetVpnResponseGateway  # noqa: PLC0415
        from ..models.vpn_device import VpnDevice  # noqa: PLC0415
        from ..models.vpn_network import VpnNetwork  # noqa: PLC0415

        d = dict(src_dict)
        network = VpnNetwork.from_dict(d.pop("network"))

        devices = []
        _devices = d.pop("devices")
        for devices_item_data in _devices:
            devices_item = VpnDevice.from_dict(devices_item_data)

            devices.append(devices_item)

        _gateways = d.pop("gateways", UNSET)
        gateways: list[GetVpnResponseGateway] | Unset = UNSET
        if _gateways is not UNSET:
            gateways = []
            for gateways_item_data in _gateways:
                gateways_item = GetVpnResponseGateway.from_dict(gateways_item_data)

                gateways.append(gateways_item)

        get_vpn_response = cls(
            network=network,
            devices=devices,
            gateways=gateways,
        )

        get_vpn_response.additional_properties = d
        return get_vpn_response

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
