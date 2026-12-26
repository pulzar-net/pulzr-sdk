from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListMulticastGroupsResponseResultItem")


@_attrs_define
class ListMulticastGroupsResponseResultItem:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        application_id (str | Unset):
        application_name (str | Unset):
        region (str | Unset):
        group_type (str | Unset):
        created_at (str | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    application_id: str | Unset = UNSET
    application_name: str | Unset = UNSET
    region: str | Unset = UNSET
    group_type: str | Unset = UNSET
    created_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        application_id = self.application_id

        application_name = self.application_name

        region = self.region

        group_type = self.group_type

        created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if application_name is not UNSET:
            field_dict["applicationName"] = application_name
        if region is not UNSET:
            field_dict["region"] = region
        if group_type is not UNSET:
            field_dict["groupType"] = group_type
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        application_id = d.pop("applicationId", UNSET)

        application_name = d.pop("applicationName", UNSET)

        region = d.pop("region", UNSET)

        group_type = d.pop("groupType", UNSET)

        created_at = d.pop("createdAt", UNSET)

        list_multicast_groups_response_result_item = cls(
            id=id,
            name=name,
            application_id=application_id,
            application_name=application_name,
            region=region,
            group_type=group_type,
            created_at=created_at,
        )

        list_multicast_groups_response_result_item.additional_properties = d
        return list_multicast_groups_response_result_item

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
