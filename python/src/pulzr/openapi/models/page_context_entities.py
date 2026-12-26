from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PageContextEntities")


@_attrs_define
class PageContextEntities:
    """
    Attributes:
        dev_eui (str | Unset):
        gateway_id (str | Unset):
        application_id (str | Unset):
        device_type_id (str | Unset):
        dashboard_id (str | Unset):
        agent_id (str | Unset):
    """

    dev_eui: str | Unset = UNSET
    gateway_id: str | Unset = UNSET
    application_id: str | Unset = UNSET
    device_type_id: str | Unset = UNSET
    dashboard_id: str | Unset = UNSET
    agent_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dev_eui = self.dev_eui

        gateway_id = self.gateway_id

        application_id = self.application_id

        device_type_id = self.device_type_id

        dashboard_id = self.dashboard_id

        agent_id = self.agent_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id
        if dashboard_id is not UNSET:
            field_dict["dashboardId"] = dashboard_id
        if agent_id is not UNSET:
            field_dict["agentId"] = agent_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dev_eui = d.pop("devEui", UNSET)

        gateway_id = d.pop("gatewayId", UNSET)

        application_id = d.pop("applicationId", UNSET)

        device_type_id = d.pop("deviceTypeId", UNSET)

        dashboard_id = d.pop("dashboardId", UNSET)

        agent_id = d.pop("agentId", UNSET)

        page_context_entities = cls(
            dev_eui=dev_eui,
            gateway_id=gateway_id,
            application_id=application_id,
            device_type_id=device_type_id,
            dashboard_id=dashboard_id,
            agent_id=agent_id,
        )

        page_context_entities.additional_properties = d
        return page_context_entities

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
