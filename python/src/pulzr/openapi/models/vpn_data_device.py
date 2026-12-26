from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VpnDataDevice")


@_attrs_define
class VpnDataDevice:
    """
    Attributes:
        id (UUID | Unset):
        name (None | str | Unset):
        revoked (bool | Unset): The device has been revoked since; its use stays the org's.
        rx_bytes (int | Unset):
        tx_bytes (int | Unset):
    """

    id: UUID | Unset = UNSET
    name: None | str | Unset = UNSET
    revoked: bool | Unset = UNSET
    rx_bytes: int | Unset = UNSET
    tx_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        revoked = self.revoked

        rx_bytes = self.rx_bytes

        tx_bytes = self.tx_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if revoked is not UNSET:
            field_dict["revoked"] = revoked
        if rx_bytes is not UNSET:
            field_dict["rxBytes"] = rx_bytes
        if tx_bytes is not UNSET:
            field_dict["txBytes"] = tx_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        revoked = d.pop("revoked", UNSET)

        rx_bytes = d.pop("rxBytes", UNSET)

        tx_bytes = d.pop("txBytes", UNSET)

        vpn_data_device = cls(
            id=id,
            name=name,
            revoked=revoked,
            rx_bytes=rx_bytes,
            tx_bytes=tx_bytes,
        )

        vpn_data_device.additional_properties = d
        return vpn_data_device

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
