from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingRow")


@_attrs_define
class OnboardingRow:
    """
    Attributes:
        name (None | str | Unset):
        dev_eui (str | Unset):
        join_eui (str | Unset):
        app_key (str | Unset):
        mac (None | str | Unset):
        qr (str | Unset):
        problem (None | str | Unset):
    """

    name: None | str | Unset = UNSET
    dev_eui: str | Unset = UNSET
    join_eui: str | Unset = UNSET
    app_key: str | Unset = UNSET
    mac: None | str | Unset = UNSET
    qr: str | Unset = UNSET
    problem: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        dev_eui = self.dev_eui

        join_eui = self.join_eui

        app_key = self.app_key

        mac: None | str | Unset
        if isinstance(self.mac, Unset):
            mac = UNSET
        else:
            mac = self.mac

        qr = self.qr

        problem: None | str | Unset
        if isinstance(self.problem, Unset):
            problem = UNSET
        else:
            problem = self.problem

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if join_eui is not UNSET:
            field_dict["joinEui"] = join_eui
        if app_key is not UNSET:
            field_dict["appKey"] = app_key
        if mac is not UNSET:
            field_dict["mac"] = mac
        if qr is not UNSET:
            field_dict["qr"] = qr
        if problem is not UNSET:
            field_dict["problem"] = problem

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        dev_eui = d.pop("devEui", UNSET)

        join_eui = d.pop("joinEui", UNSET)

        app_key = d.pop("appKey", UNSET)

        def _parse_mac(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mac = _parse_mac(d.pop("mac", UNSET))

        qr = d.pop("qr", UNSET)

        def _parse_problem(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        problem = _parse_problem(d.pop("problem", UNSET))

        onboarding_row = cls(
            name=name,
            dev_eui=dev_eui,
            join_eui=join_eui,
            app_key=app_key,
            mac=mac,
            qr=qr,
            problem=problem,
        )

        onboarding_row.additional_properties = d
        return onboarding_row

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
