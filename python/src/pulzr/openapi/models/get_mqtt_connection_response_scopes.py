from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetMqttConnectionResponseScopes")


@_attrs_define
class GetMqttConnectionResponseScopes:
    """
    Attributes:
        subscribe (str | Unset):
        publish (str | Unset):
    """

    subscribe: str | Unset = UNSET
    publish: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subscribe = self.subscribe

        publish = self.publish

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if subscribe is not UNSET:
            field_dict["subscribe"] = subscribe
        if publish is not UNSET:
            field_dict["publish"] = publish

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subscribe = d.pop("subscribe", UNSET)

        publish = d.pop("publish", UNSET)

        get_mqtt_connection_response_scopes = cls(
            subscribe=subscribe,
            publish=publish,
        )

        get_mqtt_connection_response_scopes.additional_properties = d
        return get_mqtt_connection_response_scopes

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
