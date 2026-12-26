from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.integration_template_id import (
    IntegrationTemplateId,
    check_integration_template_id,
)

if TYPE_CHECKING:
    from ..models.integration_template_settings import IntegrationTemplateSettings


T = TypeVar("T", bound="IntegrationTemplate")


@_attrs_define
class IntegrationTemplate:
    """
    Attributes:
        id (IntegrationTemplateId):
        name (str):
        description (str):
        docs (str): The vendor's ingestion API reference the template follows.
        event_types (list[str]):
        needs_readings (bool):
        batches (bool):
        settings (IntegrationTemplateSettings): JSON Schema for `settings`. Properties carry `title`, `description` (the
            hint), and `x-secret: true` for credentials.
    """

    id: IntegrationTemplateId
    name: str
    description: str
    docs: str
    event_types: list[str]
    needs_readings: bool
    batches: bool
    settings: IntegrationTemplateSettings
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str = self.id

        name = self.name

        description = self.description

        docs = self.docs

        event_types = self.event_types

        needs_readings = self.needs_readings

        batches = self.batches

        settings = self.settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "docs": docs,
                "eventTypes": event_types,
                "needsReadings": needs_readings,
                "batches": batches,
                "settings": settings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_template_settings import IntegrationTemplateSettings  # noqa: PLC0415

        d = dict(src_dict)
        id = check_integration_template_id(d.pop("id"))

        name = d.pop("name")

        description = d.pop("description")

        docs = d.pop("docs")

        event_types = cast(list[str], d.pop("eventTypes"))

        needs_readings = d.pop("needsReadings")

        batches = d.pop("batches")

        settings = IntegrationTemplateSettings.from_dict(d.pop("settings"))

        integration_template = cls(
            id=id,
            name=name,
            description=description,
            docs=docs,
            event_types=event_types,
            needs_readings=needs_readings,
            batches=batches,
            settings=settings,
        )

        integration_template.additional_properties = d
        return integration_template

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
