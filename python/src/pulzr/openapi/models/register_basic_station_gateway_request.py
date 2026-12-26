from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.register_basic_station_gateway_request_auth import (
    RegisterBasicStationGatewayRequestAuth,
    check_register_basic_station_gateway_request_auth,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RegisterBasicStationGatewayRequest")


@_attrs_define
class RegisterBasicStationGatewayRequest:
    """
    Attributes:
        gateway_id (str): The EUI on the label. Dashes and colons are ignored.
        name (str):
        org_id (UUID | Unset): Network staff only. The organization it joins.
        auth (RegisterBasicStationGatewayRequestAuth | Unset):  Default: 'token'.
    """

    gateway_id: str
    name: str
    org_id: UUID | Unset = UNSET
    auth: RegisterBasicStationGatewayRequestAuth | Unset = "token"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        name = self.name

        org_id: str | Unset = UNSET
        if not isinstance(self.org_id, Unset):
            org_id = str(self.org_id)

        auth: str | Unset = UNSET
        if not isinstance(self.auth, Unset):
            auth = self.auth

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gatewayId": gateway_id,
                "name": name,
            }
        )
        if org_id is not UNSET:
            field_dict["orgId"] = org_id
        if auth is not UNSET:
            field_dict["auth"] = auth

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gateway_id = d.pop("gatewayId")

        name = d.pop("name")

        _org_id = d.pop("orgId", UNSET)
        org_id: UUID | Unset
        if isinstance(_org_id, Unset):
            org_id = UNSET
        else:
            org_id = UUID(_org_id)

        _auth = d.pop("auth", UNSET)
        auth: RegisterBasicStationGatewayRequestAuth | Unset
        if isinstance(_auth, Unset):
            auth = UNSET
        else:
            auth = check_register_basic_station_gateway_request_auth(_auth)

        register_basic_station_gateway_request = cls(
            gateway_id=gateway_id,
            name=name,
            org_id=org_id,
            auth=auth,
        )

        register_basic_station_gateway_request.additional_properties = d
        return register_basic_station_gateway_request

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
