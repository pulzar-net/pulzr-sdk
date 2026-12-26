from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.datasheet_content_type import (
    DatasheetContentType,
    check_datasheet_content_type,
)

T = TypeVar("T", bound="Datasheet")


@_attrs_define
class Datasheet:
    """
    Attributes:
        id (UUID):
        filename (str):
        content_type (DatasheetContentType):
        size_bytes (int):
        sha256 (str):
        uploaded_by (str):
        uploaded_at (datetime.datetime):
    """

    id: UUID
    filename: str
    content_type: DatasheetContentType
    size_bytes: int
    sha256: str
    uploaded_by: str
    uploaded_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        filename = self.filename

        content_type: str = self.content_type

        size_bytes = self.size_bytes

        sha256 = self.sha256

        uploaded_by = self.uploaded_by

        uploaded_at = self.uploaded_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "filename": filename,
                "contentType": content_type,
                "sizeBytes": size_bytes,
                "sha256": sha256,
                "uploadedBy": uploaded_by,
                "uploadedAt": uploaded_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        filename = d.pop("filename")

        content_type = check_datasheet_content_type(d.pop("contentType"))

        size_bytes = d.pop("sizeBytes")

        sha256 = d.pop("sha256")

        uploaded_by = d.pop("uploadedBy")

        uploaded_at = datetime.datetime.fromisoformat(d.pop("uploadedAt"))

        datasheet = cls(
            id=id,
            filename=filename,
            content_type=content_type,
            size_bytes=size_bytes,
            sha256=sha256,
            uploaded_by=uploaded_by,
            uploaded_at=uploaded_at,
        )

        datasheet.additional_properties = d
        return datasheet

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
