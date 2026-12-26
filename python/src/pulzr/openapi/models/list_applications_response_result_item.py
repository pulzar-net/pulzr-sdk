from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListApplicationsResponseResultItem")


@_attrs_define
class ListApplicationsResponseResultItem:
    """
    Attributes:
        id (UUID):
        name (str):
        org_alias (str):
        org_name (str):
        description (str | Unset):
    """

    id: UUID
    name: str
    org_alias: str
    org_name: str
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        org_alias = self.org_alias

        org_name = self.org_name

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "orgAlias": org_alias,
                "orgName": org_name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        org_alias = d.pop("orgAlias")

        org_name = d.pop("orgName")

        description = d.pop("description", UNSET)

        list_applications_response_result_item = cls(
            id=id,
            name=name,
            org_alias=org_alias,
            org_name=org_name,
            description=description,
        )

        list_applications_response_result_item.additional_properties = d
        return list_applications_response_result_item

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
