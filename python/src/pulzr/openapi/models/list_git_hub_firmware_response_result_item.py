from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_git_hub_firmware_response_result_item_kind import (
    ListGitHubFirmwareResponseResultItemKind,
    check_list_git_hub_firmware_response_result_item_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListGitHubFirmwareResponseResultItem")


@_attrs_define
class ListGitHubFirmwareResponseResultItem:
    """
    Attributes:
        kind (ListGitHubFirmwareResponseResultItemKind | Unset):
        id (str | Unset):
        title (str | Unset):
        ref (str | Unset):
        sha (None | str | Unset):
        created_at (None | str | Unset):
        url (str | Unset):
        image_id (None | str | Unset):
    """

    kind: ListGitHubFirmwareResponseResultItemKind | Unset = UNSET
    id: str | Unset = UNSET
    title: str | Unset = UNSET
    ref: str | Unset = UNSET
    sha: None | str | Unset = UNSET
    created_at: None | str | Unset = UNSET
    url: str | Unset = UNSET
    image_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        id = self.id

        title = self.title

        ref = self.ref

        sha: None | str | Unset
        if isinstance(self.sha, Unset):
            sha = UNSET
        else:
            sha = self.sha

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        url = self.url

        image_id: None | str | Unset
        if isinstance(self.image_id, Unset):
            image_id = UNSET
        else:
            image_id = self.image_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if ref is not UNSET:
            field_dict["ref"] = ref
        if sha is not UNSET:
            field_dict["sha"] = sha
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if url is not UNSET:
            field_dict["url"] = url
        if image_id is not UNSET:
            field_dict["imageId"] = image_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: ListGitHubFirmwareResponseResultItemKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_list_git_hub_firmware_response_result_item_kind(_kind)

        id = d.pop("id", UNSET)

        title = d.pop("title", UNSET)

        ref = d.pop("ref", UNSET)

        def _parse_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sha = _parse_sha(d.pop("sha", UNSET))

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))

        url = d.pop("url", UNSET)

        def _parse_image_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_id = _parse_image_id(d.pop("imageId", UNSET))

        list_git_hub_firmware_response_result_item = cls(
            kind=kind,
            id=id,
            title=title,
            ref=ref,
            sha=sha,
            created_at=created_at,
            url=url,
            image_id=image_id,
        )

        list_git_hub_firmware_response_result_item.additional_properties = d
        return list_git_hub_firmware_response_result_item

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
