from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provision_ble_request_tags import ProvisionBleRequestTags


T = TypeVar("T", bound="ProvisionBleRequest")


@_attrs_define
class ProvisionBleRequest:
    """
    Attributes:
        mac (str): 12 hex digits, with or without colons.
        device_type (str): Device type id or "Vendor Model".
        transport (Literal['ble'] | Unset):
        application (str | Unset): Application id or name.
        name (str | Unset): Default the MAC.
        description (str | Unset):
        tags (ProvisionBleRequestTags | Unset):
        password (str | Unset): The Bluetooth password already on the beacon, to record.
        min_rssi (int | None | Unset): Ignore advertisements weaker than this.
    """

    mac: str
    device_type: str
    transport: Literal["ble"] | Unset = UNSET
    application: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    tags: ProvisionBleRequestTags | Unset = UNSET
    password: str | Unset = UNSET
    min_rssi: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mac = self.mac

        device_type = self.device_type

        transport = self.transport

        application = self.application

        name = self.name

        description = self.description

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        password = self.password

        min_rssi: int | None | Unset
        if isinstance(self.min_rssi, Unset):
            min_rssi = UNSET
        else:
            min_rssi = self.min_rssi

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mac": mac,
                "deviceType": device_type,
            }
        )
        if transport is not UNSET:
            field_dict["transport"] = transport
        if application is not UNSET:
            field_dict["application"] = application
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if tags is not UNSET:
            field_dict["tags"] = tags
        if password is not UNSET:
            field_dict["password"] = password
        if min_rssi is not UNSET:
            field_dict["minRssi"] = min_rssi

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provision_ble_request_tags import ProvisionBleRequestTags  # noqa: PLC0415

        d = dict(src_dict)
        mac = d.pop("mac")

        device_type = d.pop("deviceType")

        transport = cast(Literal["ble"] | Unset, d.pop("transport", UNSET))
        if transport != "ble" and not isinstance(transport, Unset):
            raise ValueError(f"transport must match const 'ble', got '{transport}'")

        application = d.pop("application", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: ProvisionBleRequestTags | Unset
        if isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = ProvisionBleRequestTags.from_dict(_tags)

        password = d.pop("password", UNSET)

        def _parse_min_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_rssi = _parse_min_rssi(d.pop("minRssi", UNSET))

        provision_ble_request = cls(
            mac=mac,
            device_type=device_type,
            transport=transport,
            application=application,
            name=name,
            description=description,
            tags=tags,
            password=password,
            min_rssi=min_rssi,
        )

        provision_ble_request.additional_properties = d
        return provision_ble_request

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
