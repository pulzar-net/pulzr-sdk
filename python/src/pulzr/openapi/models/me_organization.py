from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MeOrganization")


@_attrs_define
class MeOrganization:
    """
    Attributes:
        alias (str | Unset):
        display_name (str | Unset):
        via (None | str | Unset): For a managed sub-org, the managing org's alias, where the person holds the role they
            have here; null for a membership.
        parent (None | str | Unset): The alias of the org it sits under; null at the top.
        whitelabel (bool | Unset): Staff made it whitelabel, so its own mark shows beside its name.
    """

    alias: str | Unset = UNSET
    display_name: str | Unset = UNSET
    via: None | str | Unset = UNSET
    parent: None | str | Unset = UNSET
    whitelabel: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias = self.alias

        display_name = self.display_name

        via: None | str | Unset
        if isinstance(self.via, Unset):
            via = UNSET
        else:
            via = self.via

        parent: None | str | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        else:
            parent = self.parent

        whitelabel = self.whitelabel

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alias is not UNSET:
            field_dict["alias"] = alias
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if via is not UNSET:
            field_dict["via"] = via
        if parent is not UNSET:
            field_dict["parent"] = parent
        if whitelabel is not UNSET:
            field_dict["whitelabel"] = whitelabel

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alias = d.pop("alias", UNSET)

        display_name = d.pop("displayName", UNSET)

        def _parse_via(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        via = _parse_via(d.pop("via", UNSET))

        def _parse_parent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent = _parse_parent(d.pop("parent", UNSET))

        whitelabel = d.pop("whitelabel", UNSET)

        me_organization = cls(
            alias=alias,
            display_name=display_name,
            via=via,
            parent=parent,
            whitelabel=whitelabel,
        )

        me_organization.additional_properties = d
        return me_organization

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
