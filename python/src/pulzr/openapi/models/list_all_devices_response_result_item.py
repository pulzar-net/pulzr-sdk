from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_all_devices_response_result_item_transport import (
    ListAllDevicesResponseResultItemTransport,
    check_list_all_devices_response_result_item_transport,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_all_devices_response_result_item_fair_use_type_0 import (
        ListAllDevicesResponseResultItemFairUseType0,
    )


T = TypeVar("T", bound="ListAllDevicesResponseResultItem")


@_attrs_define
class ListAllDevicesResponseResultItem:
    """
    Attributes:
        dev_eui (str):
        transport (ListAllDevicesResponseResultItemTransport):
        online (bool):
        org_alias (str):
        name (None | str | Unset):
        transports (list[str] | Unset):
        device_type_id (None | str | Unset):
        device_type_name (None | str | Unset):
        type_image (None | str | Unset): Its type's picture, a URL; null for a type with none.
        application_id (None | str | Unset):
        application_name (None | str | Unset):
        last_seen (None | str | Unset):
        per_hour (float | Unset): Its uplinks an hour over the last 24 hours; 0 for none.
        gateway_id (None | str | Unset):
        fair_use (ListAllDevicesResponseResultItemFairUseType0 | None | Unset):
        org_name (str | Unset):
    """

    dev_eui: str
    transport: ListAllDevicesResponseResultItemTransport
    online: bool
    org_alias: str
    name: None | str | Unset = UNSET
    transports: list[str] | Unset = UNSET
    device_type_id: None | str | Unset = UNSET
    device_type_name: None | str | Unset = UNSET
    type_image: None | str | Unset = UNSET
    application_id: None | str | Unset = UNSET
    application_name: None | str | Unset = UNSET
    last_seen: None | str | Unset = UNSET
    per_hour: float | Unset = UNSET
    gateway_id: None | str | Unset = UNSET
    fair_use: ListAllDevicesResponseResultItemFairUseType0 | None | Unset = UNSET
    org_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_all_devices_response_result_item_fair_use_type_0 import (
            ListAllDevicesResponseResultItemFairUseType0,  # noqa: PLC0415
        )

        dev_eui = self.dev_eui

        transport: str = self.transport

        online = self.online

        org_alias = self.org_alias

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        transports: list[str] | Unset = UNSET
        if not isinstance(self.transports, Unset):
            transports = self.transports

        device_type_id: None | str | Unset
        if isinstance(self.device_type_id, Unset):
            device_type_id = UNSET
        else:
            device_type_id = self.device_type_id

        device_type_name: None | str | Unset
        if isinstance(self.device_type_name, Unset):
            device_type_name = UNSET
        else:
            device_type_name = self.device_type_name

        type_image: None | str | Unset
        if isinstance(self.type_image, Unset):
            type_image = UNSET
        else:
            type_image = self.type_image

        application_id: None | str | Unset
        if isinstance(self.application_id, Unset):
            application_id = UNSET
        else:
            application_id = self.application_id

        application_name: None | str | Unset
        if isinstance(self.application_name, Unset):
            application_name = UNSET
        else:
            application_name = self.application_name

        last_seen: None | str | Unset
        if isinstance(self.last_seen, Unset):
            last_seen = UNSET
        else:
            last_seen = self.last_seen

        per_hour = self.per_hour

        gateway_id: None | str | Unset
        if isinstance(self.gateway_id, Unset):
            gateway_id = UNSET
        else:
            gateway_id = self.gateway_id

        fair_use: dict[str, Any] | None | Unset
        if isinstance(self.fair_use, Unset):
            fair_use = UNSET
        elif isinstance(self.fair_use, ListAllDevicesResponseResultItemFairUseType0):
            fair_use = self.fair_use.to_dict()
        else:
            fair_use = self.fair_use

        org_name = self.org_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devEui": dev_eui,
                "transport": transport,
                "online": online,
                "orgAlias": org_alias,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if transports is not UNSET:
            field_dict["transports"] = transports
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if device_type_name is not UNSET:
            field_dict["deviceTypeName"] = device_type_name
        if type_image is not UNSET:
            field_dict["typeImage"] = type_image
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if application_name is not UNSET:
            field_dict["applicationName"] = application_name
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if per_hour is not UNSET:
            field_dict["perHour"] = per_hour
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if fair_use is not UNSET:
            field_dict["fairUse"] = fair_use
        if org_name is not UNSET:
            field_dict["orgName"] = org_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_all_devices_response_result_item_fair_use_type_0 import (
            ListAllDevicesResponseResultItemFairUseType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        dev_eui = d.pop("devEui")

        transport = check_list_all_devices_response_result_item_transport(
            d.pop("transport")
        )

        online = d.pop("online")

        org_alias = d.pop("orgAlias")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        transports = cast(list[str], d.pop("transports", UNSET))

        def _parse_device_type_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId", UNSET))

        def _parse_device_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_type_name = _parse_device_type_name(d.pop("deviceTypeName", UNSET))

        def _parse_type_image(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_image = _parse_type_image(d.pop("typeImage", UNSET))

        def _parse_application_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        application_id = _parse_application_id(d.pop("applicationId", UNSET))

        def _parse_application_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        application_name = _parse_application_name(d.pop("applicationName", UNSET))

        def _parse_last_seen(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_seen = _parse_last_seen(d.pop("lastSeen", UNSET))

        per_hour = d.pop("perHour", UNSET)

        def _parse_gateway_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId", UNSET))

        def _parse_fair_use(
            data: object,
        ) -> ListAllDevicesResponseResultItemFairUseType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fair_use_type_0 = (
                    ListAllDevicesResponseResultItemFairUseType0.from_dict(data)
                )

                return fair_use_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListAllDevicesResponseResultItemFairUseType0 | None | Unset, data
            )

        fair_use = _parse_fair_use(d.pop("fairUse", UNSET))

        org_name = d.pop("orgName", UNSET)

        list_all_devices_response_result_item = cls(
            dev_eui=dev_eui,
            transport=transport,
            online=online,
            org_alias=org_alias,
            name=name,
            transports=transports,
            device_type_id=device_type_id,
            device_type_name=device_type_name,
            type_image=type_image,
            application_id=application_id,
            application_name=application_name,
            last_seen=last_seen,
            per_hour=per_hour,
            gateway_id=gateway_id,
            fair_use=fair_use,
            org_name=org_name,
        )

        list_all_devices_response_result_item.additional_properties = d
        return list_all_devices_response_result_item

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
