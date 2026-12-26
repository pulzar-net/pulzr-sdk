from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.list_connected_platforms_response_result_item_allows_area import (
        ListConnectedPlatformsResponseResultItemAllowsArea,
    )


T = TypeVar("T", bound="ListConnectedPlatformsResponseResultItemAllows")


@_attrs_define
class ListConnectedPlatformsResponseResultItemAllows:
    """
    Attributes:
        areas (list[ListConnectedPlatformsResponseResultItemAllowsArea]):
        admin (bool): Acts as an org admin within those areas.
    """

    areas: list[ListConnectedPlatformsResponseResultItemAllowsArea]
    admin: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        areas = []
        for areas_item_data in self.areas:
            areas_item = areas_item_data.to_dict()
            areas.append(areas_item)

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
        from ..models.list_connected_platforms_response_result_item_allows_area import (
            ListConnectedPlatformsResponseResultItemAllowsArea,  # noqa: PLC0415
        )

        d = dict(src_dict)
        areas = []
        _areas = d.pop("areas")
        for areas_item_data in _areas:
            areas_item = ListConnectedPlatformsResponseResultItemAllowsArea.from_dict(
                areas_item_data
            )

            areas.append(areas_item)

        admin = d.pop("admin")

        list_connected_platforms_response_result_item_allows = cls(
            areas=areas,
            admin=admin,
        )

        list_connected_platforms_response_result_item_allows.additional_properties = d
        return list_connected_platforms_response_result_item_allows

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
