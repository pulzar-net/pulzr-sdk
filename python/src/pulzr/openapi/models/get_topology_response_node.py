from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_topology_response_node_role import (
    GetTopologyResponseNodeRole,
    check_get_topology_response_node_role,
)
from ..models.get_topology_response_node_type import (
    GetTopologyResponseNodeType,
    check_get_topology_response_node_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_topology_response_node_backhaul import (
        GetTopologyResponseNodeBackhaul,
    )
    from ..models.get_topology_response_node_cloud_type_0 import (
        GetTopologyResponseNodeCloudType0,
    )
    from ..models.get_topology_response_node_lan import GetTopologyResponseNodeLan
    from ..models.get_topology_response_node_position import (
        GetTopologyResponseNodePosition,
    )


T = TypeVar("T", bound="GetTopologyResponseNode")


@_attrs_define
class GetTopologyResponseNode:
    """
    Attributes:
        key (str):
        type_ (GetTopologyResponseNodeType):
        role (GetTopologyResponseNodeRole):
        dev_eui (None | str | Unset):
        gateway_id (None | str | Unset):
        name (None | str | Unset):
        protocol (str | Unset):
        foreign (bool | Unset): Another org's gateway. No name, no position.
        position (GetTopologyResponseNodePosition | None | Unset):
        online (bool | None | Unset):
        last_seen (datetime.datetime | None | Unset):
        battery (float | None | Unset): Percent, from the newest battery reading of the last two days.
        backhaul (GetTopologyResponseNodeBackhaul | Unset): A gateway's way to the internet, from its observed paths.
        cloud (GetTopologyResponseNodeCloudType0 | None | Unset): The gateway's broker connection.
        lan (GetTopologyResponseNodeLan | None | Unset): A client on a PulzrOS gateway's LAN, enrolled (`ip:` key) or
            not (`lan:<gateway>:<mac>`): where it is, and the management ports the gateway's port scan found it answering
            on, null before a scan reached it.
    """

    key: str
    type_: GetTopologyResponseNodeType
    role: GetTopologyResponseNodeRole
    dev_eui: None | str | Unset = UNSET
    gateway_id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    protocol: str | Unset = UNSET
    foreign: bool | Unset = UNSET
    position: GetTopologyResponseNodePosition | None | Unset = UNSET
    online: bool | None | Unset = UNSET
    last_seen: datetime.datetime | None | Unset = UNSET
    battery: float | None | Unset = UNSET
    backhaul: GetTopologyResponseNodeBackhaul | Unset = UNSET
    cloud: GetTopologyResponseNodeCloudType0 | None | Unset = UNSET
    lan: GetTopologyResponseNodeLan | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_topology_response_node_cloud_type_0 import (
            GetTopologyResponseNodeCloudType0,  # noqa: PLC0415
        )
        from ..models.get_topology_response_node_lan import GetTopologyResponseNodeLan  # noqa: PLC0415
        from ..models.get_topology_response_node_position import (
            GetTopologyResponseNodePosition,  # noqa: PLC0415
        )

        key = self.key

        type_: str = self.type_

        role: str = self.role

        dev_eui: None | str | Unset
        if isinstance(self.dev_eui, Unset):
            dev_eui = UNSET
        else:
            dev_eui = self.dev_eui

        gateway_id: None | str | Unset
        if isinstance(self.gateway_id, Unset):
            gateway_id = UNSET
        else:
            gateway_id = self.gateway_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        protocol = self.protocol

        foreign = self.foreign

        position: dict[str, Any] | None | Unset
        if isinstance(self.position, Unset):
            position = UNSET
        elif isinstance(self.position, GetTopologyResponseNodePosition):
            position = self.position.to_dict()
        else:
            position = self.position

        online: bool | None | Unset
        if isinstance(self.online, Unset):
            online = UNSET
        else:
            online = self.online

        last_seen: None | str | Unset
        if isinstance(self.last_seen, Unset):
            last_seen = UNSET
        elif isinstance(self.last_seen, datetime.datetime):
            last_seen = self.last_seen.isoformat()
        else:
            last_seen = self.last_seen

        battery: float | None | Unset
        if isinstance(self.battery, Unset):
            battery = UNSET
        else:
            battery = self.battery

        backhaul: dict[str, Any] | Unset = UNSET
        if not isinstance(self.backhaul, Unset):
            backhaul = self.backhaul.to_dict()

        cloud: dict[str, Any] | None | Unset
        if isinstance(self.cloud, Unset):
            cloud = UNSET
        elif isinstance(self.cloud, GetTopologyResponseNodeCloudType0):
            cloud = self.cloud.to_dict()
        else:
            cloud = self.cloud

        lan: dict[str, Any] | None | Unset
        if isinstance(self.lan, Unset):
            lan = UNSET
        elif isinstance(self.lan, GetTopologyResponseNodeLan):
            lan = self.lan.to_dict()
        else:
            lan = self.lan

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "type": type_,
                "role": role,
            }
        )
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if name is not UNSET:
            field_dict["name"] = name
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if foreign is not UNSET:
            field_dict["foreign"] = foreign
        if position is not UNSET:
            field_dict["position"] = position
        if online is not UNSET:
            field_dict["online"] = online
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if battery is not UNSET:
            field_dict["battery"] = battery
        if backhaul is not UNSET:
            field_dict["backhaul"] = backhaul
        if cloud is not UNSET:
            field_dict["cloud"] = cloud
        if lan is not UNSET:
            field_dict["lan"] = lan

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_topology_response_node_backhaul import (
            GetTopologyResponseNodeBackhaul,  # noqa: PLC0415
        )
        from ..models.get_topology_response_node_cloud_type_0 import (
            GetTopologyResponseNodeCloudType0,  # noqa: PLC0415
        )
        from ..models.get_topology_response_node_lan import GetTopologyResponseNodeLan  # noqa: PLC0415
        from ..models.get_topology_response_node_position import (
            GetTopologyResponseNodePosition,  # noqa: PLC0415
        )

        d = dict(src_dict)
        key = d.pop("key")

        type_ = check_get_topology_response_node_type(d.pop("type"))

        role = check_get_topology_response_node_role(d.pop("role"))

        def _parse_dev_eui(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dev_eui = _parse_dev_eui(d.pop("devEui", UNSET))

        def _parse_gateway_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        protocol = d.pop("protocol", UNSET)

        foreign = d.pop("foreign", UNSET)

        def _parse_position(
            data: object,
        ) -> GetTopologyResponseNodePosition | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                position_type_0 = GetTopologyResponseNodePosition.from_dict(data)

                return position_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetTopologyResponseNodePosition | None | Unset, data)

        position = _parse_position(d.pop("position", UNSET))

        def _parse_online(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        online = _parse_online(d.pop("online", UNSET))

        def _parse_last_seen(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_seen = _parse_last_seen(d.pop("lastSeen", UNSET))

        def _parse_battery(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        battery = _parse_battery(d.pop("battery", UNSET))

        _backhaul = d.pop("backhaul", UNSET)
        backhaul: GetTopologyResponseNodeBackhaul | Unset
        if isinstance(_backhaul, Unset):
            backhaul = UNSET
        else:
            backhaul = GetTopologyResponseNodeBackhaul.from_dict(_backhaul)

        def _parse_cloud(
            data: object,
        ) -> GetTopologyResponseNodeCloudType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cloud_type_0 = GetTopologyResponseNodeCloudType0.from_dict(data)

                return cloud_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetTopologyResponseNodeCloudType0 | None | Unset, data)

        cloud = _parse_cloud(d.pop("cloud", UNSET))

        def _parse_lan(data: object) -> GetTopologyResponseNodeLan | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lan_type_0 = GetTopologyResponseNodeLan.from_dict(data)

                return lan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetTopologyResponseNodeLan | None | Unset, data)

        lan = _parse_lan(d.pop("lan", UNSET))

        get_topology_response_node = cls(
            key=key,
            type_=type_,
            role=role,
            dev_eui=dev_eui,
            gateway_id=gateway_id,
            name=name,
            protocol=protocol,
            foreign=foreign,
            position=position,
            online=online,
            last_seen=last_seen,
            battery=battery,
            backhaul=backhaul,
            cloud=cloud,
            lan=lan,
        )

        get_topology_response_node.additional_properties = d
        return get_topology_response_node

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
