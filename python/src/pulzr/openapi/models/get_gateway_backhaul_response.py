from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_gateway_backhaul_response_path_type_0 import (
    GetGatewayBackhaulResponsePathType0,
    check_get_gateway_backhaul_response_path_type_0,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_gateway_backhaul_response_cellular import (
        GetGatewayBackhaulResponseCellular,
    )
    from ..models.get_gateway_backhaul_response_wireguard import (
        GetGatewayBackhaulResponseWireguard,
    )


T = TypeVar("T", bound="GetGatewayBackhaulResponse")


@_attrs_define
class GetGatewayBackhaulResponse:
    """
    Attributes:
        gateway_id (str | Unset):
        wireguard (GetGatewayBackhaulResponseWireguard | Unset):
        cellular (GetGatewayBackhaulResponseCellular | Unset):
        override (None | str | Unset):
        path (GetGatewayBackhaulResponsePathType0 | None | Unset):
        metered (bool | None | Unset):
        reachable (bool | Unset):
    """

    gateway_id: str | Unset = UNSET
    wireguard: GetGatewayBackhaulResponseWireguard | Unset = UNSET
    cellular: GetGatewayBackhaulResponseCellular | Unset = UNSET
    override: None | str | Unset = UNSET
    path: GetGatewayBackhaulResponsePathType0 | None | Unset = UNSET
    metered: bool | None | Unset = UNSET
    reachable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway_id = self.gateway_id

        wireguard: dict[str, Any] | Unset = UNSET
        if not isinstance(self.wireguard, Unset):
            wireguard = self.wireguard.to_dict()

        cellular: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cellular, Unset):
            cellular = self.cellular.to_dict()

        override: None | str | Unset
        if isinstance(self.override, Unset):
            override = UNSET
        else:
            override = self.override

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        elif isinstance(self.path, str):
            path = self.path
        else:
            path = self.path

        metered: bool | None | Unset
        if isinstance(self.metered, Unset):
            metered = UNSET
        else:
            metered = self.metered

        reachable = self.reachable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if wireguard is not UNSET:
            field_dict["wireguard"] = wireguard
        if cellular is not UNSET:
            field_dict["cellular"] = cellular
        if override is not UNSET:
            field_dict["override"] = override
        if path is not UNSET:
            field_dict["path"] = path
        if metered is not UNSET:
            field_dict["metered"] = metered
        if reachable is not UNSET:
            field_dict["reachable"] = reachable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_gateway_backhaul_response_cellular import (
            GetGatewayBackhaulResponseCellular,  # noqa: PLC0415
        )
        from ..models.get_gateway_backhaul_response_wireguard import (
            GetGatewayBackhaulResponseWireguard,  # noqa: PLC0415
        )

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        _wireguard = d.pop("wireguard", UNSET)
        wireguard: GetGatewayBackhaulResponseWireguard | Unset
        if isinstance(_wireguard, Unset):
            wireguard = UNSET
        else:
            wireguard = GetGatewayBackhaulResponseWireguard.from_dict(_wireguard)

        _cellular = d.pop("cellular", UNSET)
        cellular: GetGatewayBackhaulResponseCellular | Unset
        if isinstance(_cellular, Unset):
            cellular = UNSET
        else:
            cellular = GetGatewayBackhaulResponseCellular.from_dict(_cellular)

        def _parse_override(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        override = _parse_override(d.pop("override", UNSET))

        def _parse_path(
            data: object,
        ) -> GetGatewayBackhaulResponsePathType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                path_type_0 = check_get_gateway_backhaul_response_path_type_0(data)

                return path_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetGatewayBackhaulResponsePathType0 | None | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        def _parse_metered(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        metered = _parse_metered(d.pop("metered", UNSET))

        reachable = d.pop("reachable", UNSET)

        get_gateway_backhaul_response = cls(
            gateway_id=gateway_id,
            wireguard=wireguard,
            cellular=cellular,
            override=override,
            path=path,
            metered=metered,
            reachable=reachable,
        )

        get_gateway_backhaul_response.additional_properties = d
        return get_gateway_backhaul_response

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
