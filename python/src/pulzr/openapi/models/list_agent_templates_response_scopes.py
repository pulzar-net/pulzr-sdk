from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.list_agent_templates_response_scopes_area import (
        ListAgentTemplatesResponseScopesArea,
    )


T = TypeVar("T", bound="ListAgentTemplatesResponseScopes")


@_attrs_define
class ListAgentTemplatesResponseScopes:
    """
    Attributes:
        areas (list[ListAgentTemplatesResponseScopesArea]):
        admin (None | str):
    """

    areas: list[ListAgentTemplatesResponseScopesArea]
    admin: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        areas = []
        for areas_item_data in self.areas:
            areas_item = areas_item_data.to_dict()
            areas.append(areas_item)

        admin: None | str
        admin = self.admin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "areas": areas,
                "admin": admin,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_agent_templates_response_scopes_area import (
            ListAgentTemplatesResponseScopesArea,  # noqa: PLC0415
        )

        d = dict(src_dict)
        areas = []
        _areas = d.pop("areas")
        for areas_item_data in _areas:
            areas_item = ListAgentTemplatesResponseScopesArea.from_dict(areas_item_data)

            areas.append(areas_item)

        def _parse_admin(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        admin = _parse_admin(d.pop("admin"))

        list_agent_templates_response_scopes = cls(
            areas=areas,
            admin=admin,
        )

        list_agent_templates_response_scopes.additional_properties = d
        return list_agent_templates_response_scopes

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
