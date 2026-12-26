from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scan_gateway_ble_response_200_device_companies_item import (
        ScanGatewayBleResponse200DeviceCompaniesItem,
    )
    from ..models.scan_gateway_ble_response_200_device_service_data import (
        ScanGatewayBleResponse200DeviceServiceData,
    )


T = TypeVar("T", bound="ScanGatewayBleResponse200Device")


@_attrs_define
class ScanGatewayBleResponse200Device:
    """
    Attributes:
        mac (str | Unset):
        dev_eui (str | Unset):
        registered (bool | Unset):
        name (None | str | Unset): Its Pulzr name, when registered here.
        local_name (None | str | Unset):
        best_rssi (int | None | Unset):
        last_heard (datetime.datetime | Unset):
        frames (int | Unset):
        companies (list[ScanGatewayBleResponse200DeviceCompaniesItem] | Unset):
        services (list[str] | Unset):
        manufacturer_data (list[str] | Unset): Each record as hex, company id first (little-endian).
        service_data (ScanGatewayBleResponse200DeviceServiceData | Unset): Hex, by service UUID.
        raw (None | str | Unset): The advert (and scan response), hex.
    """

    mac: str | Unset = UNSET
    dev_eui: str | Unset = UNSET
    registered: bool | Unset = UNSET
    name: None | str | Unset = UNSET
    local_name: None | str | Unset = UNSET
    best_rssi: int | None | Unset = UNSET
    last_heard: datetime.datetime | Unset = UNSET
    frames: int | Unset = UNSET
    companies: list[ScanGatewayBleResponse200DeviceCompaniesItem] | Unset = UNSET
    services: list[str] | Unset = UNSET
    manufacturer_data: list[str] | Unset = UNSET
    service_data: ScanGatewayBleResponse200DeviceServiceData | Unset = UNSET
    raw: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mac = self.mac

        dev_eui = self.dev_eui

        registered = self.registered

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        local_name: None | str | Unset
        if isinstance(self.local_name, Unset):
            local_name = UNSET
        else:
            local_name = self.local_name

        best_rssi: int | None | Unset
        if isinstance(self.best_rssi, Unset):
            best_rssi = UNSET
        else:
            best_rssi = self.best_rssi

        last_heard: str | Unset = UNSET
        if not isinstance(self.last_heard, Unset):
            last_heard = self.last_heard.isoformat()

        frames = self.frames

        companies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.companies, Unset):
            companies = []
            for companies_item_data in self.companies:
                companies_item = companies_item_data.to_dict()
                companies.append(companies_item)

        services: list[str] | Unset = UNSET
        if not isinstance(self.services, Unset):
            services = self.services

        manufacturer_data: list[str] | Unset = UNSET
        if not isinstance(self.manufacturer_data, Unset):
            manufacturer_data = self.manufacturer_data

        service_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.service_data, Unset):
            service_data = self.service_data.to_dict()

        raw: None | str | Unset
        if isinstance(self.raw, Unset):
            raw = UNSET
        else:
            raw = self.raw

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mac is not UNSET:
            field_dict["mac"] = mac
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if registered is not UNSET:
            field_dict["registered"] = registered
        if name is not UNSET:
            field_dict["name"] = name
        if local_name is not UNSET:
            field_dict["localName"] = local_name
        if best_rssi is not UNSET:
            field_dict["bestRssi"] = best_rssi
        if last_heard is not UNSET:
            field_dict["lastHeard"] = last_heard
        if frames is not UNSET:
            field_dict["frames"] = frames
        if companies is not UNSET:
            field_dict["companies"] = companies
        if services is not UNSET:
            field_dict["services"] = services
        if manufacturer_data is not UNSET:
            field_dict["manufacturerData"] = manufacturer_data
        if service_data is not UNSET:
            field_dict["serviceData"] = service_data
        if raw is not UNSET:
            field_dict["raw"] = raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scan_gateway_ble_response_200_device_companies_item import (
            ScanGatewayBleResponse200DeviceCompaniesItem,  # noqa: PLC0415
        )
        from ..models.scan_gateway_ble_response_200_device_service_data import (
            ScanGatewayBleResponse200DeviceServiceData,  # noqa: PLC0415
        )

        d = dict(src_dict)
        mac = d.pop("mac", UNSET)

        dev_eui = d.pop("devEui", UNSET)

        registered = d.pop("registered", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_local_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        local_name = _parse_local_name(d.pop("localName", UNSET))

        def _parse_best_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        best_rssi = _parse_best_rssi(d.pop("bestRssi", UNSET))

        _last_heard = d.pop("lastHeard", UNSET)
        last_heard: datetime.datetime | Unset
        if isinstance(_last_heard, Unset):
            last_heard = UNSET
        else:
            last_heard = datetime.datetime.fromisoformat(_last_heard)

        frames = d.pop("frames", UNSET)

        _companies = d.pop("companies", UNSET)
        companies: list[ScanGatewayBleResponse200DeviceCompaniesItem] | Unset = UNSET
        if _companies is not UNSET:
            companies = []
            for companies_item_data in _companies:
                companies_item = ScanGatewayBleResponse200DeviceCompaniesItem.from_dict(
                    companies_item_data
                )

                companies.append(companies_item)

        services = cast(list[str], d.pop("services", UNSET))

        manufacturer_data = cast(list[str], d.pop("manufacturerData", UNSET))

        _service_data = d.pop("serviceData", UNSET)
        service_data: ScanGatewayBleResponse200DeviceServiceData | Unset
        if isinstance(_service_data, Unset):
            service_data = UNSET
        else:
            service_data = ScanGatewayBleResponse200DeviceServiceData.from_dict(
                _service_data
            )

        def _parse_raw(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        raw = _parse_raw(d.pop("raw", UNSET))

        scan_gateway_ble_response_200_device = cls(
            mac=mac,
            dev_eui=dev_eui,
            registered=registered,
            name=name,
            local_name=local_name,
            best_rssi=best_rssi,
            last_heard=last_heard,
            frames=frames,
            companies=companies,
            services=services,
            manufacturer_data=manufacturer_data,
            service_data=service_data,
            raw=raw,
        )

        scan_gateway_ble_response_200_device.additional_properties = d
        return scan_gateway_ble_response_200_device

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
