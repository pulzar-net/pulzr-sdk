from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.set_up_basic_station_request_auth import (
    SetUpBasicStationRequestAuth,
    check_set_up_basic_station_request_auth,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetUpBasicStationRequest")


@_attrs_define
class SetUpBasicStationRequest:
    """
    Attributes:
        auth (SetUpBasicStationRequestAuth | Unset):
    """

    auth: SetUpBasicStationRequestAuth | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        auth: str | Unset = UNSET
        if not isinstance(self.auth, Unset):
            auth = self.auth

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if auth is not UNSET:
            field_dict["auth"] = auth

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _auth = d.pop("auth", UNSET)
        auth: SetUpBasicStationRequestAuth | Unset
        if isinstance(_auth, Unset):
            auth = UNSET
        else:
            auth = check_set_up_basic_station_request_auth(_auth)

        set_up_basic_station_request = cls(
            auth=auth,
        )

        set_up_basic_station_request.additional_properties = d
        return set_up_basic_station_request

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
