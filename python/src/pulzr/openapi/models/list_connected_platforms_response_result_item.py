from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_connected_platforms_response_result_item_allows import (
        ListConnectedPlatformsResponseResultItemAllows,
    )


T = TypeVar("T", bound="ListConnectedPlatformsResponseResultItem")


@_attrs_define
class ListConnectedPlatformsResponseResultItem:
    """
    Attributes:
        platform (str): The platform's id.
        name (str):
        connected_at (datetime.datetime):
        allows (ListConnectedPlatformsResponseResultItemAllows):
        on_behalf_of (None | str | Unset): Whom the connection is for on the platform's side, as the platform named it.
        connected_by (None | str | Unset):
    """

    platform: str
    name: str
    connected_at: datetime.datetime
    allows: ListConnectedPlatformsResponseResultItemAllows
    on_behalf_of: None | str | Unset = UNSET
    connected_by: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform

        name = self.name

        connected_at = self.connected_at.isoformat()

        allows = self.allows.to_dict()

        on_behalf_of: None | str | Unset
        if isinstance(self.on_behalf_of, Unset):
            on_behalf_of = UNSET
        else:
            on_behalf_of = self.on_behalf_of

        connected_by: None | str | Unset
        if isinstance(self.connected_by, Unset):
            connected_by = UNSET
        else:
            connected_by = self.connected_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
                "name": name,
                "connectedAt": connected_at,
                "allows": allows,
            }
        )
        if on_behalf_of is not UNSET:
            field_dict["onBehalfOf"] = on_behalf_of
        if connected_by is not UNSET:
            field_dict["connectedBy"] = connected_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_connected_platforms_response_result_item_allows import (
            ListConnectedPlatformsResponseResultItemAllows,  # noqa: PLC0415
        )

        d = dict(src_dict)
        platform = d.pop("platform")

        name = d.pop("name")

        connected_at = datetime.datetime.fromisoformat(d.pop("connectedAt"))

        allows = ListConnectedPlatformsResponseResultItemAllows.from_dict(
            d.pop("allows")
        )

        def _parse_on_behalf_of(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        on_behalf_of = _parse_on_behalf_of(d.pop("onBehalfOf", UNSET))

        def _parse_connected_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connected_by = _parse_connected_by(d.pop("connectedBy", UNSET))

        list_connected_platforms_response_result_item = cls(
            platform=platform,
            name=name,
            connected_at=connected_at,
            allows=allows,
            on_behalf_of=on_behalf_of,
            connected_by=connected_by,
        )

        list_connected_platforms_response_result_item.additional_properties = d
        return list_connected_platforms_response_result_item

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
