from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GatewayBleSniffSniff")


@_attrs_define
class GatewayBleSniffSniff:
    """
    Attributes:
        on (bool | Unset):
        until (datetime.datetime | None | Unset): Null while on means until turned off.
        listen_until (datetime.datetime | None | Unset): Add Device's listen window, which sniffs without the rules.
        min_rssi (int | None | Unset):
        companies (list[int] | Unset):
        names (list[str] | Unset):
        macs (list[str] | Unset):
    """

    on: bool | Unset = UNSET
    until: datetime.datetime | None | Unset = UNSET
    listen_until: datetime.datetime | None | Unset = UNSET
    min_rssi: int | None | Unset = UNSET
    companies: list[int] | Unset = UNSET
    names: list[str] | Unset = UNSET
    macs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        on = self.on

        until: None | str | Unset
        if isinstance(self.until, Unset):
            until = UNSET
        elif isinstance(self.until, datetime.datetime):
            until = self.until.isoformat()
        else:
            until = self.until

        listen_until: None | str | Unset
        if isinstance(self.listen_until, Unset):
            listen_until = UNSET
        elif isinstance(self.listen_until, datetime.datetime):
            listen_until = self.listen_until.isoformat()
        else:
            listen_until = self.listen_until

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
        field_dict.update({})
        if on is not UNSET:
            field_dict["on"] = on
        if until is not UNSET:
            field_dict["until"] = until
        if listen_until is not UNSET:
            field_dict["listenUntil"] = listen_until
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
        on = d.pop("on", UNSET)

        def _parse_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                until_type_0 = datetime.datetime.fromisoformat(data)

                return until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        until = _parse_until(d.pop("until", UNSET))

        def _parse_listen_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                listen_until_type_0 = datetime.datetime.fromisoformat(data)

                return listen_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        listen_until = _parse_listen_until(d.pop("listenUntil", UNSET))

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

        gateway_ble_sniff_sniff = cls(
            on=on,
            until=until,
            listen_until=listen_until,
            min_rssi=min_rssi,
            companies=companies,
            names=names,
            macs=macs,
        )

        gateway_ble_sniff_sniff.additional_properties = d
        return gateway_ble_sniff_sniff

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
