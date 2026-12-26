from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_connected_platforms_response_result_item_allows_area_access import (
    ListConnectedPlatformsResponseResultItemAllowsAreaAccess,
    check_list_connected_platforms_response_result_item_allows_area_access,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListConnectedPlatformsResponseResultItemAllowsArea")


@_attrs_define
class ListConnectedPlatformsResponseResultItemAllowsArea:
    """
    Attributes:
        area (str | Unset):
        label (str | Unset):
        access (ListConnectedPlatformsResponseResultItemAllowsAreaAccess | Unset):
    """

    area: str | Unset = UNSET
    label: str | Unset = UNSET
    access: ListConnectedPlatformsResponseResultItemAllowsAreaAccess | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        area = self.area

        label = self.label

        access: str | Unset = UNSET
        if not isinstance(self.access, Unset):
            access = self.access

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if area is not UNSET:
            field_dict["area"] = area
        if label is not UNSET:
            field_dict["label"] = label
        if access is not UNSET:
            field_dict["access"] = access

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        area = d.pop("area", UNSET)

        label = d.pop("label", UNSET)

        _access = d.pop("access", UNSET)
        access: ListConnectedPlatformsResponseResultItemAllowsAreaAccess | Unset
        if isinstance(_access, Unset):
            access = UNSET
        else:
            access = (
                check_list_connected_platforms_response_result_item_allows_area_access(
                    _access
                )
            )

        list_connected_platforms_response_result_item_allows_area = cls(
            area=area,
            label=label,
            access=access,
        )

        list_connected_platforms_response_result_item_allows_area.additional_properties = d
        return list_connected_platforms_response_result_item_allows_area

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
