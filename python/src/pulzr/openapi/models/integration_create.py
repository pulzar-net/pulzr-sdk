from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_create_settings import IntegrationCreateSettings


T = TypeVar("T", bound="IntegrationCreate")


@_attrs_define
class IntegrationCreate:
    """
    Attributes:
        template (str):
        name (str):
        settings (IntegrationCreateSettings):
        event_types (list[str] | Unset):
        application_ids (list[UUID] | Unset):
    """

    template: str
    name: str
    settings: IntegrationCreateSettings
    event_types: list[str] | Unset = UNSET
    application_ids: list[UUID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        template = self.template

        name = self.name

        settings = self.settings.to_dict()

        event_types: list[str] | Unset = UNSET
        if not isinstance(self.event_types, Unset):
            event_types = self.event_types

        application_ids: list[str] | Unset = UNSET
        if not isinstance(self.application_ids, Unset):
            application_ids = []
            for application_ids_item_data in self.application_ids:
                application_ids_item = str(application_ids_item_data)
                application_ids.append(application_ids_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "template": template,
                "name": name,
                "settings": settings,
            }
        )
        if event_types is not UNSET:
            field_dict["eventTypes"] = event_types
        if application_ids is not UNSET:
            field_dict["applicationIds"] = application_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_create_settings import IntegrationCreateSettings  # noqa: PLC0415

        d = dict(src_dict)
        template = d.pop("template")

        name = d.pop("name")

        settings = IntegrationCreateSettings.from_dict(d.pop("settings"))

        event_types = cast(list[str], d.pop("eventTypes", UNSET))

        _application_ids = d.pop("applicationIds", UNSET)
        application_ids: list[UUID] | Unset = UNSET
        if _application_ids is not UNSET:
            application_ids = []
            for application_ids_item_data in _application_ids:
                application_ids_item = UUID(application_ids_item_data)

                application_ids.append(application_ids_item)

        integration_create = cls(
            template=template,
            name=name,
            settings=settings,
            event_types=event_types,
            application_ids=application_ids,
        )

        integration_create.additional_properties = d
        return integration_create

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
