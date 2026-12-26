from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_network import GatewayNetwork


T = TypeVar("T", bound="GetGatewayNetworkResponse")


@_attrs_define
class GetGatewayNetworkResponse:
    """
    Attributes:
        gateway_id (str):
        wireguard (GatewayNetwork | None):
        cellular (GatewayNetwork | None):
        ssh_ca (bool | Unset): The gateway trusts the platform's SSH certificate authority.
    """

    gateway_id: str
    wireguard: GatewayNetwork | None
    cellular: GatewayNetwork | None
    ssh_ca: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gateway_network import GatewayNetwork  # noqa: PLC0415

        gateway_id = self.gateway_id

        wireguard: dict[str, Any] | None
        if isinstance(self.wireguard, GatewayNetwork):
            wireguard = self.wireguard.to_dict()
        else:
            wireguard = self.wireguard

        cellular: dict[str, Any] | None
        if isinstance(self.cellular, GatewayNetwork):
            cellular = self.cellular.to_dict()
        else:
            cellular = self.cellular

        ssh_ca = self.ssh_ca

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gatewayId": gateway_id,
                "wireguard": wireguard,
                "cellular": cellular,
            }
        )
        if ssh_ca is not UNSET:
            field_dict["sshCa"] = ssh_ca

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_network import GatewayNetwork  # noqa: PLC0415

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId")

        def _parse_wireguard(data: object) -> GatewayNetwork | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                wireguard_type_0 = GatewayNetwork.from_dict(data)

                return wireguard_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayNetwork | None, data)

        wireguard = _parse_wireguard(d.pop("wireguard"))

        def _parse_cellular(data: object) -> GatewayNetwork | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cellular_type_0 = GatewayNetwork.from_dict(data)

                return cellular_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GatewayNetwork | None, data)

        cellular = _parse_cellular(d.pop("cellular"))

        ssh_ca = d.pop("sshCa", UNSET)

        get_gateway_network_response = cls(
            gateway_id=gateway_id,
            wireguard=wireguard,
            cellular=cellular,
            ssh_ca=ssh_ca,
        )

        get_gateway_network_response.additional_properties = d
        return get_gateway_network_response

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
