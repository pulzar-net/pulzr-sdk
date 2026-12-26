from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.adapter_device_credentials import AdapterDeviceCredentials


T = TypeVar("T", bound="AddAdapterDeviceRequest")


@_attrs_define
class AddAdapterDeviceRequest:
    """
    Attributes:
        device_key (str): As the discovery has it, e.g. modbus:<gateway EUI>.<bus>.<unit>
        name (str):
        application (str | Unset): Application id or name. Required, except for a unit behind an IP device, which
            defaults to that device's.
        device_type (UUID | Unset):
        description (str | Unset):
        gateway (str | Unset): For an ext key nobody has reported yet, whose type has a driver that will report it, the
            gateway it is behind.
        address (str | Unset): Its IPv4 address on the gateway's LAN, where its type's driver reaches it.
        credentials (AdapterDeviceCredentials | Unset): The login a device's driver uses on it. Sealed; never answered
            back.
    """

    device_key: str
    name: str
    application: str | Unset = UNSET
    device_type: UUID | Unset = UNSET
    description: str | Unset = UNSET
    gateway: str | Unset = UNSET
    address: str | Unset = UNSET
    credentials: AdapterDeviceCredentials | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_key = self.device_key

        name = self.name

        application = self.application

        device_type: str | Unset = UNSET
        if not isinstance(self.device_type, Unset):
            device_type = str(self.device_type)

        description = self.description

        gateway = self.gateway

        address = self.address

        credentials: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credentials, Unset):
            credentials = self.credentials.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deviceKey": device_key,
                "name": name,
            }
        )
        if application is not UNSET:
            field_dict["application"] = application
        if device_type is not UNSET:
            field_dict["deviceType"] = device_type
        if description is not UNSET:
            field_dict["description"] = description
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if address is not UNSET:
            field_dict["address"] = address
        if credentials is not UNSET:
            field_dict["credentials"] = credentials

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.adapter_device_credentials import AdapterDeviceCredentials  # noqa: PLC0415

        d = dict(src_dict)
        device_key = d.pop("deviceKey")

        name = d.pop("name")

        application = d.pop("application", UNSET)

        _device_type = d.pop("deviceType", UNSET)
        device_type: UUID | Unset
        if isinstance(_device_type, Unset):
            device_type = UNSET
        else:
            device_type = UUID(_device_type)

        description = d.pop("description", UNSET)

        gateway = d.pop("gateway", UNSET)

        address = d.pop("address", UNSET)

        _credentials = d.pop("credentials", UNSET)
        credentials: AdapterDeviceCredentials | Unset
        if isinstance(_credentials, Unset):
            credentials = UNSET
        else:
            credentials = AdapterDeviceCredentials.from_dict(_credentials)

        add_adapter_device_request = cls(
            device_key=device_key,
            name=name,
            application=application,
            device_type=device_type,
            description=description,
            gateway=gateway,
            address=address,
            credentials=credentials,
        )

        add_adapter_device_request.additional_properties = d
        return add_adapter_device_request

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
