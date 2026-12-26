from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.enroll_ip_device_response_broker import EnrollIpDeviceResponseBroker
    from ..models.enroll_ip_device_response_wireguard_type_0 import (
        EnrollIpDeviceResponseWireguardType0,
    )


T = TypeVar("T", bound="EnrollIpDeviceResponse")


@_attrs_define
class EnrollIpDeviceResponse:
    """
    Attributes:
        eui (str | Unset):
        certificate (str | Unset):
        ca_chain (str | Unset): The CA the broker's server certificate chains to.
        broker (EnrollIpDeviceResponseBroker | Unset):
        assertion_key (str | Unset): P-256 public key that verifies X-Parkeze-Assertion.
        wireguard (EnrollIpDeviceResponseWireguardType0 | None | Unset):
    """

    eui: str | Unset = UNSET
    certificate: str | Unset = UNSET
    ca_chain: str | Unset = UNSET
    broker: EnrollIpDeviceResponseBroker | Unset = UNSET
    assertion_key: str | Unset = UNSET
    wireguard: EnrollIpDeviceResponseWireguardType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.enroll_ip_device_response_wireguard_type_0 import (
            EnrollIpDeviceResponseWireguardType0,  # noqa: PLC0415
        )

        eui = self.eui

        certificate = self.certificate

        ca_chain = self.ca_chain

        broker: dict[str, Any] | Unset = UNSET
        if not isinstance(self.broker, Unset):
            broker = self.broker.to_dict()

        assertion_key = self.assertion_key

        wireguard: dict[str, Any] | None | Unset
        if isinstance(self.wireguard, Unset):
            wireguard = UNSET
        elif isinstance(self.wireguard, EnrollIpDeviceResponseWireguardType0):
            wireguard = self.wireguard.to_dict()
        else:
            wireguard = self.wireguard

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if eui is not UNSET:
            field_dict["eui"] = eui
        if certificate is not UNSET:
            field_dict["certificate"] = certificate
        if ca_chain is not UNSET:
            field_dict["caChain"] = ca_chain
        if broker is not UNSET:
            field_dict["broker"] = broker
        if assertion_key is not UNSET:
            field_dict["assertionKey"] = assertion_key
        if wireguard is not UNSET:
            field_dict["wireguard"] = wireguard

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enroll_ip_device_response_broker import (
            EnrollIpDeviceResponseBroker,  # noqa: PLC0415
        )
        from ..models.enroll_ip_device_response_wireguard_type_0 import (
            EnrollIpDeviceResponseWireguardType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        eui = d.pop("eui", UNSET)

        certificate = d.pop("certificate", UNSET)

        ca_chain = d.pop("caChain", UNSET)

        _broker = d.pop("broker", UNSET)
        broker: EnrollIpDeviceResponseBroker | Unset
        if isinstance(_broker, Unset):
            broker = UNSET
        else:
            broker = EnrollIpDeviceResponseBroker.from_dict(_broker)

        assertion_key = d.pop("assertionKey", UNSET)

        def _parse_wireguard(
            data: object,
        ) -> EnrollIpDeviceResponseWireguardType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                wireguard_type_0 = EnrollIpDeviceResponseWireguardType0.from_dict(data)

                return wireguard_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EnrollIpDeviceResponseWireguardType0 | None | Unset, data)

        wireguard = _parse_wireguard(d.pop("wireguard", UNSET))

        enroll_ip_device_response = cls(
            eui=eui,
            certificate=certificate,
            ca_chain=ca_chain,
            broker=broker,
            assertion_key=assertion_key,
            wireguard=wireguard,
        )

        enroll_ip_device_response.additional_properties = d
        return enroll_ip_device_response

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
