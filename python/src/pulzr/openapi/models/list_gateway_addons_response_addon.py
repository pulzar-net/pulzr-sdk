from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_gateway_addons_response_addon_reported_type_0 import (
        ListGatewayAddonsResponseAddonReportedType0,
    )


T = TypeVar("T", bound="ListGatewayAddonsResponseAddon")


@_attrs_define
class ListGatewayAddonsResponseAddon:
    """
    Attributes:
        name (str | Unset):
        title (str | Unset):
        caps (list[str] | Unset):
        bytes_ (int | Unset): Its own package and everything it brings (the catalog's upstream): the most an install
            downloads.
        installed_bytes (int | Unset):
        built_in (bool | Unset):
        locked (bool | Unset):
        reported (ListGatewayAddonsResponseAddonReportedType0 | None | Unset):
    """

    name: str | Unset = UNSET
    title: str | Unset = UNSET
    caps: list[str] | Unset = UNSET
    bytes_: int | Unset = UNSET
    installed_bytes: int | Unset = UNSET
    built_in: bool | Unset = UNSET
    locked: bool | Unset = UNSET
    reported: ListGatewayAddonsResponseAddonReportedType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_gateway_addons_response_addon_reported_type_0 import (
            ListGatewayAddonsResponseAddonReportedType0,  # noqa: PLC0415
        )

        name = self.name

        title = self.title

        caps: list[str] | Unset = UNSET
        if not isinstance(self.caps, Unset):
            caps = self.caps

        bytes_ = self.bytes_

        installed_bytes = self.installed_bytes

        built_in = self.built_in

        locked = self.locked

        reported: dict[str, Any] | None | Unset
        if isinstance(self.reported, Unset):
            reported = UNSET
        elif isinstance(self.reported, ListGatewayAddonsResponseAddonReportedType0):
            reported = self.reported.to_dict()
        else:
            reported = self.reported

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if title is not UNSET:
            field_dict["title"] = title
        if caps is not UNSET:
            field_dict["caps"] = caps
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_
        if installed_bytes is not UNSET:
            field_dict["installedBytes"] = installed_bytes
        if built_in is not UNSET:
            field_dict["builtIn"] = built_in
        if locked is not UNSET:
            field_dict["locked"] = locked
        if reported is not UNSET:
            field_dict["reported"] = reported

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_gateway_addons_response_addon_reported_type_0 import (
            ListGatewayAddonsResponseAddonReportedType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        title = d.pop("title", UNSET)

        caps = cast(list[str], d.pop("caps", UNSET))

        bytes_ = d.pop("bytes", UNSET)

        installed_bytes = d.pop("installedBytes", UNSET)

        built_in = d.pop("builtIn", UNSET)

        locked = d.pop("locked", UNSET)

        def _parse_reported(
            data: object,
        ) -> ListGatewayAddonsResponseAddonReportedType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reported_type_0 = ListGatewayAddonsResponseAddonReportedType0.from_dict(
                    data
                )

                return reported_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListGatewayAddonsResponseAddonReportedType0 | None | Unset, data
            )

        reported = _parse_reported(d.pop("reported", UNSET))

        list_gateway_addons_response_addon = cls(
            name=name,
            title=title,
            caps=caps,
            bytes_=bytes_,
            installed_bytes=installed_bytes,
            built_in=built_in,
            locked=locked,
            reported=reported,
        )

        list_gateway_addons_response_addon.additional_properties = d
        return list_gateway_addons_response_addon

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
