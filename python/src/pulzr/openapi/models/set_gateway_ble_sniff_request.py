from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.set_gateway_ble_sniff_request_hours_type_0 import (
    SetGatewayBleSniffRequestHoursType0,
    check_set_gateway_ble_sniff_request_hours_type_0,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetGatewayBleSniffRequest")


@_attrs_define
class SetGatewayBleSniffRequest:
    """
    Attributes:
        sniff (bool):
        hours (None | SetGatewayBleSniffRequestHoursType0 | Unset): How long; none for until turned off.
        min_rssi (int | None | Unset):
        companies (list[int] | Unset):
        names (list[str] | Unset):
        macs (list[str] | Unset):
    """

    sniff: bool
    hours: None | SetGatewayBleSniffRequestHoursType0 | Unset = UNSET
    min_rssi: int | None | Unset = UNSET
    companies: list[int] | Unset = UNSET
    names: list[str] | Unset = UNSET
    macs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sniff = self.sniff

        hours: int | None | Unset
        if isinstance(self.hours, Unset):
            hours = UNSET
        elif isinstance(self.hours, int):
            hours = self.hours
        else:
            hours = self.hours

        min_rssi: int | None | Unset
        if isinstance(self.min_rssi, Unset):
            min_rssi = UNSET
        else:
            min_rssi = self.min_rssi

        companies: list[int] | Unset = UNSET
        if not isinstance(self.companies, Unset):
            companies = self.companies

        names: list[str] | Unset = UNSET
        if not isinstance(self.names, Unset):
            names = self.names

        macs: list[str] | Unset = UNSET
        if not isinstance(self.macs, Unset):
            macs = self.macs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sniff": sniff,
            }
        )
        if hours is not UNSET:
            field_dict["hours"] = hours
        if min_rssi is not UNSET:
            field_dict["minRssi"] = min_rssi
        if companies is not UNSET:
            field_dict["companies"] = companies
        if names is not UNSET:
            field_dict["names"] = names
        if macs is not UNSET:
            field_dict["macs"] = macs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sniff = d.pop("sniff")

        def _parse_hours(
            data: object,
        ) -> None | SetGatewayBleSniffRequestHoursType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                hours_type_0 = check_set_gateway_ble_sniff_request_hours_type_0(data)

                return hours_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetGatewayBleSniffRequestHoursType0 | Unset, data)

        hours = _parse_hours(d.pop("hours", UNSET))

        def _parse_min_rssi(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_rssi = _parse_min_rssi(d.pop("minRssi", UNSET))

        companies = cast(list[int], d.pop("companies", UNSET))

        names = cast(list[str], d.pop("names", UNSET))

        macs = cast(list[str], d.pop("macs", UNSET))

        set_gateway_ble_sniff_request = cls(
            sniff=sniff,
            hours=hours,
            min_rssi=min_rssi,
            companies=companies,
            names=names,
            macs=macs,
        )

        set_gateway_ble_sniff_request.additional_properties = d
        return set_gateway_ble_sniff_request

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
