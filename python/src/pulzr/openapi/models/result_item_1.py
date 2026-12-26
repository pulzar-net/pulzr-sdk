from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.result_item_1_tags import ResultItem1Tags


T = TypeVar("T", bound="ResultItem1")


@_attrs_define
class ResultItem1:
    """
    Attributes:
        dev_eui (str):
        transport (Literal['ble']):
        mac (str):
        name (str):
        description (str):
        application_id (UUID):
        tenant_id (str):
        device_profile_id (None):
        device_type_id (UUID):
        tags (ResultItem1Tags):
        min_rssi (int | None):
        device_type_name (str): Vendor and model of its device type.
    """

    dev_eui: str
    transport: Literal["ble"]
    mac: str
    name: str
    description: str
    application_id: UUID
    tenant_id: str
    device_profile_id: None
    device_type_id: UUID
    tags: ResultItem1Tags
    min_rssi: int | None
    device_type_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        transport = self.transport

        mac = self.mac

        name = self.name

        description = self.description

        application_id = str(self.application_id)

        tenant_id = self.tenant_id

        device_profile_id = self.device_profile_id

        device_type_id = str(self.device_type_id)

        tags = self.tags.to_dict()

        min_rssi: int | None
        min_rssi = self.min_rssi

        device_type_name = self.device_type_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "transport": transport,
                "mac": mac,
                "name": name,
                "description": description,
                "applicationId": application_id,
                "tenantId": tenant_id,
                "deviceProfileId": device_profile_id,
                "deviceTypeId": device_type_id,
                "tags": tags,
                "minRssi": min_rssi,
                "deviceTypeName": device_type_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.result_item_1_tags import ResultItem1Tags  # noqa: PLC0415

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        transport = cast(Literal["ble"], d.pop("transport"))
        if transport != "ble":
            raise ValueError(f"transport must match const 'ble', got '{transport}'")

        mac = d.pop("mac")

        name = d.pop("name")

        description = d.pop("description")

        application_id = UUID(d.pop("applicationId"))

        tenant_id = d.pop("tenantId")

        device_profile_id = d.pop("deviceProfileId")

        device_type_id = UUID(d.pop("deviceTypeId"))

        tags = ResultItem1Tags.from_dict(d.pop("tags"))

        def _parse_min_rssi(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        min_rssi = _parse_min_rssi(d.pop("minRssi"))

        device_type_name = d.pop("deviceTypeName")

        result_item_1 = cls(
            dev_eui=dev_eui,
            transport=transport,
            mac=mac,
            name=name,
            description=description,
            application_id=application_id,
            tenant_id=tenant_id,
            device_profile_id=device_profile_id,
            device_type_id=device_type_id,
            tags=tags,
            min_rssi=min_rssi,
            device_type_name=device_type_name,
        )

        result_item_1.additional_properties = d
        return result_item_1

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
