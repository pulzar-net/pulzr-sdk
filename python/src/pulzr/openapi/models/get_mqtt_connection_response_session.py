from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_mqtt_connection_response_session_key import (
        GetMqttConnectionResponseSessionKey,
    )


T = TypeVar("T", bound="GetMqttConnectionResponseSession")


@_attrs_define
class GetMqttConnectionResponseSession:
    """
    Attributes:
        client_id (str | Unset):
        connected_at (datetime.datetime | Unset):
        key (GetMqttConnectionResponseSessionKey | Unset):
    """

    client_id: str | Unset = UNSET
    connected_at: datetime.datetime | Unset = UNSET
    key: GetMqttConnectionResponseSessionKey | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        connected_at: str | Unset = UNSET
        if not isinstance(self.connected_at, Unset):
            connected_at = self.connected_at.isoformat()

        key: dict[str, Any] | Unset = UNSET
        if not isinstance(self.key, Unset):
            key = self.key.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if client_id is not UNSET:
            field_dict["clientId"] = client_id
        if connected_at is not UNSET:
            field_dict["connectedAt"] = connected_at
        if key is not UNSET:
            field_dict["key"] = key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_mqtt_connection_response_session_key import (
            GetMqttConnectionResponseSessionKey,  # noqa: PLC0415
        )

        d = dict(src_dict)
        client_id = d.pop("clientId", UNSET)

        _connected_at = d.pop("connectedAt", UNSET)
        connected_at: datetime.datetime | Unset
        if isinstance(_connected_at, Unset):
            connected_at = UNSET
        else:
            connected_at = datetime.datetime.fromisoformat(_connected_at)

        _key = d.pop("key", UNSET)
        key: GetMqttConnectionResponseSessionKey | Unset
        if isinstance(_key, Unset):
            key = UNSET
        else:
            key = GetMqttConnectionResponseSessionKey.from_dict(_key)

        get_mqtt_connection_response_session = cls(
            client_id=client_id,
            connected_at=connected_at,
            key=key,
        )

        get_mqtt_connection_response_session.additional_properties = d
        return get_mqtt_connection_response_session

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
