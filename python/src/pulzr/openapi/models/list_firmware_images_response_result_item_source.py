from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_firmware_images_response_result_item_source_kind import (
    ListFirmwareImagesResponseResultItemSourceKind,
    check_list_firmware_images_response_result_item_source_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListFirmwareImagesResponseResultItemSource")


@_attrs_define
class ListFirmwareImagesResponseResultItemSource:
    """Where an image taken from the type's GitHub repository came from; null for an upload.

    Attributes:
        kind (ListFirmwareImagesResponseResultItemSourceKind | Unset):
        ref (str | Unset): The release's tag or the build's branch.
        sha (None | str | Unset):
        url (str | Unset):
    """

    kind: ListFirmwareImagesResponseResultItemSourceKind | Unset = UNSET
    ref: str | Unset = UNSET
    sha: None | str | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        ref = self.ref

        sha: None | str | Unset
        if isinstance(self.sha, Unset):
            sha = UNSET
        else:
            sha = self.sha

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if ref is not UNSET:
            field_dict["ref"] = ref
        if sha is not UNSET:
            field_dict["sha"] = sha
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: ListFirmwareImagesResponseResultItemSourceKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_list_firmware_images_response_result_item_source_kind(_kind)

        ref = d.pop("ref", UNSET)

        def _parse_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sha = _parse_sha(d.pop("sha", UNSET))

        url = d.pop("url", UNSET)

        list_firmware_images_response_result_item_source = cls(
            kind=kind,
            ref=ref,
            sha=sha,
            url=url,
        )

        list_firmware_images_response_result_item_source.additional_properties = d
        return list_firmware_images_response_result_item_source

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
