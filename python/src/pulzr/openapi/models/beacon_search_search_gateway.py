from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BeaconSearchSearchGateway")


@_attrs_define
class BeaconSearchSearchGateway:
    """
    Attributes:
        gateway_id (str | Unset):
        name (None | str | Unset):
        applied (bool | Unset): The gateway has taken the search.
        settings_state (None | str | Unset):
    """

    gateway_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    applied: bool | Unset = UNSET
    settings_state: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        applied = self.applied

        settings_state: None | str | Unset
        if isinstance(self.settings_state, Unset):
            settings_state = UNSET
        else:
            settings_state = self.settings_state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if name is not UNSET:
            field_dict["name"] = name
        if applied is not UNSET:
            field_dict["applied"] = applied
        if settings_state is not UNSET:
            field_dict["settingsState"] = settings_state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        applied = d.pop("applied", UNSET)

        def _parse_settings_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        settings_state = _parse_settings_state(d.pop("settingsState", UNSET))

        beacon_search_search_gateway = cls(
            gateway_id=gateway_id,
            name=name,
            applied=applied,
            settings_state=settings_state,
        )

        beacon_search_search_gateway.additional_properties = d
        return beacon_search_search_gateway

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
