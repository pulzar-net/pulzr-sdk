from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.adapter_device_protocol import (
    AdapterDeviceProtocol,
    check_adapter_device_protocol,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adapter_device_state_type_0 import AdapterDeviceStateType0
    from ..models.adapter_device_tags import AdapterDeviceTags


T = TypeVar("T", bound="AdapterDevice")


@_attrs_define
class AdapterDevice:
    """
    Attributes:
        dev_eui (str | Unset):
        device_key (str | Unset):
        adapter (str | Unset): edge-<gateway EUI> or dev-<IP device EUI>.
        gateway_id (None | str | Unset): The gateway, for an edge- adapter.
        ip_device_eui (None | str | Unset): The IP device, for a dev- adapter.
        protocol (AdapterDeviceProtocol | Unset):
        application_id (str | Unset):
        device_type_id (None | str | Unset):
        name (str | Unset):
        description (None | str | Unset):
        tags (AdapterDeviceTags | Unset):
        state (AdapterDeviceStateType0 | None | Unset): The adapter's last state for it (online, last_heard, ...).
        address (None | str | Unset): Where its type's driver reaches it on the gateway's LAN.
        has_credentials (bool | Unset): Whether it holds a login for its driver. The login is never answered.
        credentials_refused (bool | Unset): The device refused that login from its web UI through Pulzr, until it is set
            again.
        state_at (datetime.datetime | None | Unset):
        created_at (datetime.datetime | Unset):
    """

    dev_eui: str | Unset = UNSET
    device_key: str | Unset = UNSET
    adapter: str | Unset = UNSET
    gateway_id: None | str | Unset = UNSET
    ip_device_eui: None | str | Unset = UNSET
    protocol: AdapterDeviceProtocol | Unset = UNSET
    application_id: str | Unset = UNSET
    device_type_id: None | str | Unset = UNSET
    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    tags: AdapterDeviceTags | Unset = UNSET
    state: AdapterDeviceStateType0 | None | Unset = UNSET
    address: None | str | Unset = UNSET
    has_credentials: bool | Unset = UNSET
    credentials_refused: bool | Unset = UNSET
    state_at: datetime.datetime | None | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.adapter_device_state_type_0 import AdapterDeviceStateType0  # noqa: PLC0415

        dev_eui = self.dev_eui

        device_key = self.device_key

        adapter = self.adapter

        gateway_id: None | str | Unset
        if isinstance(self.gateway_id, Unset):
            gateway_id = UNSET
        else:
            gateway_id = self.gateway_id

        ip_device_eui: None | str | Unset
        if isinstance(self.ip_device_eui, Unset):
            ip_device_eui = UNSET
        else:
            ip_device_eui = self.ip_device_eui

        protocol: str | Unset = UNSET
        if not isinstance(self.protocol, Unset):
            protocol = self.protocol

        application_id = self.application_id

        device_type_id: None | str | Unset
        if isinstance(self.device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = self.device_type_id

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        state: dict[str, Any] | None | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        elif isinstance(self.state, AdapterDeviceStateType0):
            state = self.state.to_dict()
        else:
            state = self.state

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        has_credentials = self.has_credentials

        credentials_refused = self.credentials_refused

        state_at: None | str | Unset
        if isinstance(self.state_at, Unset):
            state_at = UNSET
        elif isinstance(self.state_at, datetime.datetime):
            state_at = self.state_at.isoformat()
        else:
            state_at = self.state_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if device_key is not UNSET:
            field_dict["deviceKey"] = device_key
        if adapter is not UNSET:
            field_dict["adapter"] = adapter
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if ip_device_eui is not UNSET:
            field_dict["ipDeviceEui"] = ip_device_eui
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if tags is not UNSET:
            field_dict["tags"] = tags
        if state is not UNSET:
            field_dict["state"] = state
        if address is not UNSET:
            field_dict["address"] = address
        if has_credentials is not UNSET:
            field_dict["hasCredentials"] = has_credentials
        if credentials_refused is not UNSET:
            field_dict["credentialsRefused"] = credentials_refused
        if state_at is not UNSET:
            field_dict["stateAt"] = state_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.adapter_device_state_type_0 import AdapterDeviceStateType0  # noqa: PLC0415
        from ..models.adapter_device_tags import AdapterDeviceTags  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        device_key = d.pop("deviceKey", UNSET)

        adapter = d.pop("adapter", UNSET)

        def _parse_gateway_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId", UNSET))

        def _parse_ip_device_eui(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_device_eui = _parse_ip_device_eui(d.pop("ipDeviceEui", UNSET))

        _protocol = d.pop("protocol", UNSET)
        protocol: AdapterDeviceProtocol | Unset
        if isinstance(_protocol, Unset):
            protocol = UNSET
        else:
            protocol = check_adapter_device_protocol(_protocol)

        application_id = d.pop("applicationId", UNSET)

        def _parse_device_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId", UNSET))

        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _tags = d.pop("tags", UNSET)
        tags: AdapterDeviceTags | Unset
        if isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = AdapterDeviceTags.from_dict(_tags)

        def _parse_state(data: object) -> AdapterDeviceStateType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                state_type_0 = AdapterDeviceStateType0.from_dict(data)

                return state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AdapterDeviceStateType0 | None | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))

        has_credentials = d.pop("hasCredentials", UNSET)

        credentials_refused = d.pop("credentialsRefused", UNSET)

        def _parse_state_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_at_type_0 = datetime.datetime.fromisoformat(data)

                return state_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        state_at = _parse_state_at(d.pop("stateAt", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        adapter_device = cls(
            dev_eui=dev_eui,
            device_key=device_key,
            adapter=adapter,
            gateway_id=gateway_id,
            ip_device_eui=ip_device_eui,
            protocol=protocol,
            application_id=application_id,
            device_type_id=device_type_id,
            name=name,
            description=description,
            tags=tags,
            state=state,
            address=address,
            has_credentials=has_credentials,
            credentials_refused=credentials_refused,
            state_at=state_at,
            created_at=created_at,
        )

        adapter_device.additional_properties = d
        return adapter_device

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
