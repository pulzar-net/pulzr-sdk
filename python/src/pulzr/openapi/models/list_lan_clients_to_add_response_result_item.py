from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_lan_clients_to_add_response_result_item_suggested_type import (
        ListLanClientsToAddResponseResultItemSuggestedType,
    )


T = TypeVar("T", bound="ListLanClientsToAddResponseResultItem")


@_attrs_define
class ListLanClientsToAddResponseResultItem:
    """
    Attributes:
        gateway_id (str | Unset):
        gateway_name (str | Unset):
        mac (str | Unset):
        ip (str | Unset):
        hostname (None | str | Unset):
        port (None | str | Unset):
        online (bool | Unset):
        last_seen (datetime.datetime | None | Unset):
        suggested_type (ListLanClientsToAddResponseResultItemSuggestedType | None | Unset): The type whose codec
            recognized it (pulzr.identify), for a person to confirm.
    """

    gateway_id: str | Unset = UNSET
    gateway_name: str | Unset = UNSET
    mac: str | Unset = UNSET
    ip: str | Unset = UNSET
    hostname: None | str | Unset = UNSET
    port: None | str | Unset = UNSET
    online: bool | Unset = UNSET
    last_seen: datetime.datetime | None | Unset = UNSET
    suggested_type: (
        ListLanClientsToAddResponseResultItemSuggestedType | None | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_lan_clients_to_add_response_result_item_suggested_type import (
            ListLanClientsToAddResponseResultItemSuggestedType,  # noqa: PLC0415
        )

        gateway_id = self.gateway_id

        gateway_name = self.gateway_name

        mac = self.mac

        ip = self.ip

        hostname: None | str | Unset
        if isinstance(self.hostname, Unset):
            hostname = UNSET
        else:
            hostname = self.hostname

        port: None | str | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        online = self.online

        last_seen: None | str | Unset
        if isinstance(self.last_seen, Unset):
            last_seen = UNSET
        elif isinstance(self.last_seen, datetime.datetime):
            last_seen = self.last_seen.isoformat()
        else:
            last_seen = self.last_seen

        suggested_type: dict[str, Any] | None | Unset
        if isinstance(self.suggested_type, Unset):
            suggested_type = UNSET
        elif isinstance(
            self.suggested_type, ListLanClientsToAddResponseResultItemSuggestedType
        ):
            suggested_type = self.suggested_type.to_dict()
        else:
            suggested_type = self.suggested_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if gateway_name is not UNSET:
            field_dict["gatewayName"] = gateway_name
        if mac is not UNSET:
            field_dict["mac"] = mac
        if ip is not UNSET:
            field_dict["ip"] = ip
        if hostname is not UNSET:
            field_dict["hostname"] = hostname
        if port is not UNSET:
            field_dict["port"] = port
        if online is not UNSET:
            field_dict["online"] = online
        if last_seen is not UNSET:
            field_dict["lastSeen"] = last_seen
        if suggested_type is not UNSET:
            field_dict["suggestedType"] = suggested_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_lan_clients_to_add_response_result_item_suggested_type import (
            ListLanClientsToAddResponseResultItemSuggestedType,  # noqa: PLC0415
        )

        d = dict(src_dict)
        gateway_id = d.pop("gatewayId", UNSET)

        gateway_name = d.pop("gatewayName", UNSET)

        mac = d.pop("mac", UNSET)

        ip = d.pop("ip", UNSET)

        def _parse_hostname(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hostname = _parse_hostname(d.pop("hostname", UNSET))

        def _parse_port(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        online = d.pop("online", UNSET)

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

        def _parse_suggested_type(
            data: object,
        ) -> ListLanClientsToAddResponseResultItemSuggestedType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                suggested_type_type_0 = (
                    ListLanClientsToAddResponseResultItemSuggestedType.from_dict(data)
                )

                return suggested_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListLanClientsToAddResponseResultItemSuggestedType | None | Unset, data
            )

        suggested_type = _parse_suggested_type(d.pop("suggestedType", UNSET))

        list_lan_clients_to_add_response_result_item = cls(
            gateway_id=gateway_id,
            gateway_name=gateway_name,
            mac=mac,
            ip=ip,
            hostname=hostname,
            port=port,
            online=online,
            last_seen=last_seen,
            suggested_type=suggested_type,
        )

        list_lan_clients_to_add_response_result_item.additional_properties = d
        return list_lan_clients_to_add_response_result_item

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
