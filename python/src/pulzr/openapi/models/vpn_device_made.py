from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vpn_device_made_key_origin import (
    VpnDeviceMadeKeyOrigin,
    check_vpn_device_made_key_origin,
)
from ..models.vpn_device_made_state import (
    VpnDeviceMadeState,
    check_vpn_device_made_state,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tunnel import Tunnel
    from ..models.vpn_device_month import VpnDeviceMonth
    from ..models.vpn_device_owner import VpnDeviceOwner


T = TypeVar("T", bound="VpnDeviceMade")


@_attrs_define
class VpnDeviceMade:
    """
    Attributes:
        id (UUID | Unset):
        name (str | Unset):
        address (str | Unset):
        public_key (str | Unset):
        key_origin (VpnDeviceMadeKeyOrigin | Unset):
        owner (None | Unset | VpnDeviceOwner):
        state (VpnDeviceMadeState | Unset):
        enabled (bool | Unset):
        expires_at (datetime.datetime | None | Unset):
        created_at (datetime.datetime | Unset):
        created_by (None | str | Unset):
        rotated_at (datetime.datetime | None | Unset):
        last_handshake (int | None | Unset): Unix seconds.
        online (bool | Unset): A handshake in the last three minutes.
        endpoint (None | str | Unset): Where the device last dialed from.
        rx (int | None | Unset): Bytes the hub received from it.
        tx (int | None | Unset): Bytes the hub sent it.
        month (VpnDeviceMonth | Unset): This month's VPN data (UTC), what the plan's allowance counts. Only in the list.
        tunnel (Tunnel | Unset):
        private_key (str | Unset): Only when the keypair was made here. Not kept.
        config (str | Unset): The wg-quick file, only when the keypair was made here.
    """

    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    address: str | Unset = UNSET
    public_key: str | Unset = UNSET
    key_origin: VpnDeviceMadeKeyOrigin | Unset = UNSET
    owner: None | Unset | VpnDeviceOwner = UNSET
    state: VpnDeviceMadeState | Unset = UNSET
    enabled: bool | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    created_by: None | str | Unset = UNSET
    rotated_at: datetime.datetime | None | Unset = UNSET
    last_handshake: int | None | Unset = UNSET
    online: bool | Unset = UNSET
    endpoint: None | str | Unset = UNSET
    rx: int | None | Unset = UNSET
    tx: int | None | Unset = UNSET
    month: VpnDeviceMonth | Unset = UNSET
    tunnel: Tunnel | Unset = UNSET
    private_key: str | Unset = UNSET
    config: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.vpn_device_owner import VpnDeviceOwner  # noqa: PLC0415

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        address = self.address

        public_key = self.public_key

        key_origin: str | Unset = UNSET
        if not isinstance(self.key_origin, Unset):
            key_origin = self.key_origin

        owner: dict[str, Any] | None | Unset
        if isinstance(self.owner, Unset):
            owner = UNSET
        elif isinstance(self.owner, VpnDeviceOwner):
            owner = self.owner.to_dict()
        else:
            owner = self.owner

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        enabled = self.enabled

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        rotated_at: None | str | Unset
        if isinstance(self.rotated_at, Unset):
            rotated_at = UNSET
        elif isinstance(self.rotated_at, datetime.datetime):
            rotated_at = self.rotated_at.isoformat()
        else:
            rotated_at = self.rotated_at

        last_handshake: int | None | Unset
        if isinstance(self.last_handshake, Unset):
            last_handshake = UNSET
        else:
            last_handshake = self.last_handshake

        online = self.online

        endpoint: None | str | Unset
        if isinstance(self.endpoint, Unset):
            endpoint = UNSET
        else:
            endpoint = self.endpoint

        rx: int | None | Unset
        if isinstance(self.rx, Unset):
            rx = UNSET
        else:
            rx = self.rx

        tx: int | None | Unset
        if isinstance(self.tx, Unset):
            tx = UNSET
        else:
            tx = self.tx

        month: dict[str, Any] | Unset = UNSET
        if not isinstance(self.month, Unset):
            month = self.month.to_dict()

        tunnel: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tunnel, Unset):
            tunnel = self.tunnel.to_dict()

        private_key = self.private_key

        config = self.config

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if address is not UNSET:
            field_dict["address"] = address
        if public_key is not UNSET:
            field_dict["publicKey"] = public_key
        if key_origin is not UNSET:
            field_dict["keyOrigin"] = key_origin
        if owner is not UNSET:
            field_dict["owner"] = owner
        if state is not UNSET:
            field_dict["state"] = state
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if rotated_at is not UNSET:
            field_dict["rotatedAt"] = rotated_at
        if last_handshake is not UNSET:
            field_dict["lastHandshake"] = last_handshake
        if online is not UNSET:
            field_dict["online"] = online
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if rx is not UNSET:
            field_dict["rx"] = rx
        if tx is not UNSET:
            field_dict["tx"] = tx
        if month is not UNSET:
            field_dict["month"] = month
        if tunnel is not UNSET:
            field_dict["tunnel"] = tunnel
        if private_key is not UNSET:
            field_dict["privateKey"] = private_key
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tunnel import Tunnel  # noqa: PLC0415
        from ..models.vpn_device_month import VpnDeviceMonth  # noqa: PLC0415
        from ..models.vpn_device_owner import VpnDeviceOwner  # noqa: PLC0415

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        address = d.pop("address", UNSET)

        public_key = d.pop("publicKey", UNSET)

        _key_origin = d.pop("keyOrigin", UNSET)
        key_origin: VpnDeviceMadeKeyOrigin | Unset
        if isinstance(_key_origin, Unset):
            key_origin = UNSET
        else:
            key_origin = check_vpn_device_made_key_origin(_key_origin)

        def _parse_owner(data: object) -> None | Unset | VpnDeviceOwner:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                owner_type_0 = VpnDeviceOwner.from_dict(data)

                return owner_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VpnDeviceOwner, data)

        owner = _parse_owner(d.pop("owner", UNSET))

        _state = d.pop("state", UNSET)
        state: VpnDeviceMadeState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_vpn_device_made_state(_state)

        enabled = d.pop("enabled", UNSET)

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))

        def _parse_rotated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rotated_at_type_0 = datetime.datetime.fromisoformat(data)

                return rotated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        rotated_at = _parse_rotated_at(d.pop("rotatedAt", UNSET))

        def _parse_last_handshake(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        last_handshake = _parse_last_handshake(d.pop("lastHandshake", UNSET))

        online = d.pop("online", UNSET)

        def _parse_endpoint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        endpoint = _parse_endpoint(d.pop("endpoint", UNSET))

        def _parse_rx(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rx = _parse_rx(d.pop("rx", UNSET))

        def _parse_tx(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx = _parse_tx(d.pop("tx", UNSET))

        _month = d.pop("month", UNSET)
        month: VpnDeviceMonth | Unset
        if isinstance(_month, Unset):
            month = UNSET
        else:
            month = VpnDeviceMonth.from_dict(_month)

        _tunnel = d.pop("tunnel", UNSET)
        tunnel: Tunnel | Unset
        if isinstance(_tunnel, Unset):
            tunnel = UNSET
        else:
            tunnel = Tunnel.from_dict(_tunnel)

        private_key = d.pop("privateKey", UNSET)

        config = d.pop("config", UNSET)

        vpn_device_made = cls(
            id=id,
            name=name,
            address=address,
            public_key=public_key,
            key_origin=key_origin,
            owner=owner,
            state=state,
            enabled=enabled,
            expires_at=expires_at,
            created_at=created_at,
            created_by=created_by,
            rotated_at=rotated_at,
            last_handshake=last_handshake,
            online=online,
            endpoint=endpoint,
            rx=rx,
            tx=tx,
            month=month,
            tunnel=tunnel,
            private_key=private_key,
            config=config,
        )

        vpn_device_made.additional_properties = d
        return vpn_device_made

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
