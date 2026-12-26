from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.device_path_kind import DevicePathKind, check_device_path_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="DevicePath")


@_attrs_define
class DevicePath:
    """How the network has observed the device is reached. A path is observed, never asserted by the device.

    Attributes:
        kind (DevicePathKind | Unset):
        gateway_eui (None | str | Unset):
        lan_address (None | str | Unset):
        seen_at (datetime.datetime | Unset):
        pinned_gateway_eui (None | str | Unset):
    """

    kind: DevicePathKind | Unset = UNSET
    gateway_eui: None | str | Unset = UNSET
    lan_address: None | str | Unset = UNSET
    seen_at: datetime.datetime | Unset = UNSET
    pinned_gateway_eui: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        gateway_eui: None | str | Unset
        if isinstance(self.gateway_eui, Unset):
            gateway_eui = UNSET
        else:
            gateway_eui = self.gateway_eui

        lan_address: None | str | Unset
        if isinstance(self.lan_address, Unset):
            lan_address = UNSET
        else:
            lan_address = self.lan_address

        seen_at: str | Unset = UNSET
        if not isinstance(self.seen_at, Unset):
            seen_at = self.seen_at.isoformat()

        pinned_gateway_eui: None | str | Unset
        if isinstance(self.pinned_gateway_eui, Unset):
            pinned_gateway_eui = UNSET
        else:
            pinned_gateway_eui = self.pinned_gateway_eui

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if gateway_eui is not UNSET:
            field_dict["gatewayEui"] = gateway_eui
        if lan_address is not UNSET:
            field_dict["lanAddress"] = lan_address
        if seen_at is not UNSET:
            field_dict["seenAt"] = seen_at
        if pinned_gateway_eui is not UNSET:
            field_dict["pinnedGatewayEui"] = pinned_gateway_eui

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: DevicePathKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_device_path_kind(_kind)

        def _parse_gateway_eui(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_eui = _parse_gateway_eui(d.pop("gatewayEui", UNSET))

        def _parse_lan_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lan_address = _parse_lan_address(d.pop("lanAddress", UNSET))

        _seen_at = d.pop("seenAt", UNSET)
        seen_at: datetime.datetime | Unset
        if isinstance(_seen_at, Unset):
            seen_at = UNSET
        else:
            seen_at = datetime.datetime.fromisoformat(_seen_at)

        def _parse_pinned_gateway_eui(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pinned_gateway_eui = _parse_pinned_gateway_eui(d.pop("pinnedGatewayEui", UNSET))

        device_path = cls(
            kind=kind,
            gateway_eui=gateway_eui,
            lan_address=lan_address,
            seen_at=seen_at,
            pinned_gateway_eui=pinned_gateway_eui,
        )

        device_path.additional_properties = d
        return device_path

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
