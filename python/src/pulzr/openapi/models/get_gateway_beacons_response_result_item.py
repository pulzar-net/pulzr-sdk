from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_gateway_beacons_response_result_item_company import (
        GetGatewayBeaconsResponseResultItemCompany,
    )


T = TypeVar("T", bound="GetGatewayBeaconsResponseResultItem")


@_attrs_define
class GetGatewayBeaconsResponseResultItem:
    """
    Attributes:
        mac (str | Unset):
        dev_eui (str | Unset):
        name (None | str | Unset):
        org_name (None | str | Unset):
        registered (bool | Unset):
        last_heard (datetime.datetime | Unset):
        best_rssi (int | None | Unset):
        mean_rssi (int | None | Unset):
        frames (int | Unset): Adverts in the window.
        local_name (None | str | Unset): The latest advert's local name.
        companies (list[GetGatewayBeaconsResponseResultItemCompany] | Unset): Company Identifiers in its Manufacturer
            Specific Data.
        services (list[str] | Unset): Service UUIDs listed or with service data, 16 and 32-bit as hex.
        tx_power (int | None | Unset):
        adv_type (int | None | Unset):
        raw (None | str | Unset): The latest advert (and scan response), hex.
    """

    mac: str | Unset = UNSET
    dev_eui: str | Unset = UNSET
    name: None | str | Unset = UNSET
    org_name: None | str | Unset = UNSET
    registered: bool | Unset = UNSET
    last_heard: datetime.datetime | Unset = UNSET
    best_rssi: int | None | Unset = UNSET
    mean_rssi: int | None | Unset = UNSET
    frames: int | Unset = UNSET
    local_name: None | str | Unset = UNSET
    companies: list[GetGatewayBeaconsResponseResultItemCompany] | Unset = UNSET
    services: list[str] | Unset = UNSET
    tx_power: int | None | Unset = UNSET
    adv_type: int | None | Unset = UNSET
    raw: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mac = self.mac

        dev_eui = self.dev_eui

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        org_name: None | str | Unset
        if isinstance(self.org_name, Unset):
            org_name = UNSET
        else:
            org_name = self.org_name

        registered = self.registered

        last_heard: str | Unset = UNSET
        if not isinstance(self.last_heard, Unset):
            last_heard = self.last_heard.isoformat()

        best_rssi: int | None | Unset
        if isinstance(self.best_rssi, Unset):
            best_rssi = UNSET
        else:
            best_rssi = self.best_rssi

        mean_rssi: int | None | Unset
        if isinstance(self.mean_rssi, Unset):
            mean_rssi = UNSET
        else:
            mean_rssi = self.mean_rssi

        frames = self.frames

        local_name: None | str | Unset
        if isinstance(self.local_name, Unset):
            local_name = UNSET
        else:
            local_name = self.local_name

        companies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.companies, Unset):
            companies = []
            for companies_item_data in self.companies:
                companies_item = companies_item_data.to_dict()
                companies.append(companies_item)

        services: list[str] | Unset = UNSET
        if not isinstance(self.services, Unset):
            services = self.services

        tx_power: int | None | Unset
        if isinstance(self.tx_power, Unset):
            tx_power = UNSET
        else:
            tx_power = self.tx_power

        adv_type: int | None | Unset
        if isinstance(self.adv_type, Unset):
            adv_type = UNSET
        else:
            adv_type = self.adv_type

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
        if name is not UNSET:
            field_dict["name"] = name
        if org_name is not UNSET:
            field_dict["orgName"] = org_name
        if registered is not UNSET:
            field_dict["registered"] = registered
        if last_heard is not UNSET:
            field_dict["lastHeard"] = last_heard
        if best_rssi is not UNSET:
            field_dict["bestRssi"] = best_rssi
        if mean_rssi is not UNSET:
            field_dict["meanRssi"] = mean_rssi
        if frames is not UNSET:
            field_dict["frames"] = frames
        if local_name is not UNSET:
            field_dict["localName"] = local_name
        if companies is not UNSET:
            field_dict["companies"] = companies
        if services is not UNSET:
            field_dict["services"] = services
        if tx_power is not UNSET:
            field_dict["txPower"] = tx_power
        if adv_type is not UNSET:
            field_dict["advType"] = adv_type
        if raw is not UNSET:
            field_dict["raw"] = raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_gateway_beacons_response_result_item_company import (
            GetGatewayBeaconsResponseResultItemCompany,  # noqa: PLC0415
        )

        d = dict(src_dict)
        mac = d.pop("mac", UNSET)

        dev_eui = d.pop("devEui", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_org_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        org_name = _parse_org_name(d.pop("orgName", UNSET))

        registered = d.pop("registered", UNSET)

        _last_heard = d.pop("lastHeard", UNSET)
        last_heard: datetime.datetime | Unset
        if isinstance(_last_heard, Unset):
            last_heard = UNSET
        else:
            last_heard = datetime.datetime.fromisoformat(_last_heard)

        def _parse_best_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        best_rssi = _parse_best_rssi(d.pop("bestRssi", UNSET))

        def _parse_mean_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        mean_rssi = _parse_mean_rssi(d.pop("meanRssi", UNSET))

        frames = d.pop("frames", UNSET)

        def _parse_local_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        local_name = _parse_local_name(d.pop("localName", UNSET))

        _companies = d.pop("companies", UNSET)
        companies: list[GetGatewayBeaconsResponseResultItemCompany] | Unset = UNSET
        if _companies is not UNSET:
            companies = []
            for companies_item_data in _companies:
                companies_item = GetGatewayBeaconsResponseResultItemCompany.from_dict(
                    companies_item_data
                )

                companies.append(companies_item)

        services = cast(list[str], d.pop("services", UNSET))

        def _parse_tx_power(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tx_power = _parse_tx_power(d.pop("txPower", UNSET))

        def _parse_adv_type(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        adv_type = _parse_adv_type(d.pop("advType", UNSET))

        def _parse_raw(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        raw = _parse_raw(d.pop("raw", UNSET))

        get_gateway_beacons_response_result_item = cls(
            mac=mac,
            dev_eui=dev_eui,
            name=name,
            org_name=org_name,
            registered=registered,
            last_heard=last_heard,
            best_rssi=best_rssi,
            mean_rssi=mean_rssi,
            frames=frames,
            local_name=local_name,
            companies=companies,
            services=services,
            tx_power=tx_power,
            adv_type=adv_type,
            raw=raw,
        )

        get_gateway_beacons_response_result_item.additional_properties = d
        return get_gateway_beacons_response_result_item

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
