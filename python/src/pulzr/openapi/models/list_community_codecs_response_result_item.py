from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListCommunityCodecsResponseResultItem")


@_attrs_define
class ListCommunityCodecsResponseResultItem:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        vendor (str | Unset):
        description (None | str | Unset):
        kinds (list[str] | Unset):
        repo (str | Unset):
        ref (str | Unset):
        commit (str | Unset):
        path (str | Unset):
        maintainers (list[str] | Unset):
        logo (None | str | Unset):
        untested (bool | Unset):
        repository (str | Unset):
        device_type_id (None | Unset | UUID):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    vendor: str | Unset = UNSET
    description: None | str | Unset = UNSET
    kinds: list[str] | Unset = UNSET
    repo: str | Unset = UNSET
    ref: str | Unset = UNSET
    commit: str | Unset = UNSET
    path: str | Unset = UNSET
    maintainers: list[str] | Unset = UNSET
    logo: None | str | Unset = UNSET
    untested: bool | Unset = UNSET
    repository: str | Unset = UNSET
    device_type_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        vendor = self.vendor

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        kinds: list[str] | Unset = UNSET
        if not isinstance(self.kinds, Unset):
            kinds = self.kinds

        repo = self.repo

        ref = self.ref

        commit = self.commit

        path = self.path

        maintainers: list[str] | Unset = UNSET
        if not isinstance(self.maintainers, Unset):
            maintainers = self.maintainers

        logo: None | str | Unset
        if isinstance(self.logo, Unset):
            logo = UNSET
        else:
            logo = self.logo

        untested = self.untested

        repository = self.repository

        device_type_id: None | str | Unset
        if isinstance(self.device_type_id, Unset):
            device_type_id = UNSET
        elif isinstance(self.device_type_id, UUID):
            device_type_id = str(self.device_type_id)
        else:
            device_type_id = self.device_type_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if description is not UNSET:
            field_dict["description"] = description
        if kinds is not UNSET:
            field_dict["kinds"] = kinds
        if repo is not UNSET:
            field_dict["repo"] = repo
        if ref is not UNSET:
            field_dict["ref"] = ref
        if commit is not UNSET:
            field_dict["commit"] = commit
        if path is not UNSET:
            field_dict["path"] = path
        if maintainers is not UNSET:
            field_dict["maintainers"] = maintainers
        if logo is not UNSET:
            field_dict["logo"] = logo
        if untested is not UNSET:
            field_dict["untested"] = untested
        if repository is not UNSET:
            field_dict["repository"] = repository
        if device_type_id is not UNSET:
            field_dict["deviceTypeId"] = device_type_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        vendor = d.pop("vendor", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        kinds = cast(list[str], d.pop("kinds", UNSET))

        repo = d.pop("repo", UNSET)

        ref = d.pop("ref", UNSET)

        commit = d.pop("commit", UNSET)

        path = d.pop("path", UNSET)

        maintainers = cast(list[str], d.pop("maintainers", UNSET))

        def _parse_logo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo = _parse_logo(d.pop("logo", UNSET))

        untested = d.pop("untested", UNSET)

        repository = d.pop("repository", UNSET)

        def _parse_device_type_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                device_type_id_type_0 = UUID(data)

                return device_type_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        device_type_id = _parse_device_type_id(d.pop("deviceTypeId", UNSET))

        list_community_codecs_response_result_item = cls(
            id=id,
            name=name,
            vendor=vendor,
            description=description,
            kinds=kinds,
            repo=repo,
            ref=ref,
            commit=commit,
            path=path,
            maintainers=maintainers,
            logo=logo,
            untested=untested,
            repository=repository,
            device_type_id=device_type_id,
        )

        list_community_codecs_response_result_item.additional_properties = d
        return list_community_codecs_response_result_item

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
