from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_ble_sniff_sniff import GatewayBleSniffSniff
    from ..models.gateway_ble_sniff_storage import GatewayBleSniffStorage


T = TypeVar("T", bound="GatewayBleSniff")


@_attrs_define
class GatewayBleSniff:
    """
    Attributes:
        sniff (GatewayBleSniffSniff | Unset):
        controller (bool | Unset): Whether the gateway takes sniffing settings (a PulzrOS Bluetooth controller).
        storage (GatewayBleSniffStorage | Unset):
    """

    sniff: GatewayBleSniffSniff | Unset = UNSET
    controller: bool | Unset = UNSET
    storage: GatewayBleSniffStorage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sniff: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sniff, Unset):
            sniff = self.sniff.to_dict()

        controller = self.controller

        storage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.storage, Unset):
            storage = self.storage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sniff is not UNSET:
            field_dict["sniff"] = sniff
        if controller is not UNSET:
            field_dict["controller"] = controller
        if storage is not UNSET:
            field_dict["storage"] = storage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_ble_sniff_sniff import GatewayBleSniffSniff  # noqa: PLC0415
        from ..models.gateway_ble_sniff_storage import GatewayBleSniffStorage  # noqa: PLC0415

        d = dict(src_dict)
        _sniff = d.pop("sniff", UNSET)
        sniff: GatewayBleSniffSniff | Unset
        if isinstance(_sniff, Unset):
            sniff = UNSET
        else:
            sniff = GatewayBleSniffSniff.from_dict(_sniff)

        controller = d.pop("controller", UNSET)

        _storage = d.pop("storage", UNSET)
        storage: GatewayBleSniffStorage | Unset
        if isinstance(_storage, Unset):
            storage = UNSET
        else:
            storage = GatewayBleSniffStorage.from_dict(_storage)

        gateway_ble_sniff = cls(
            sniff=sniff,
            controller=controller,
            storage=storage,
        )

        gateway_ble_sniff.additional_properties = d
        return gateway_ble_sniff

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
