from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateScanRequestRequest")


@_attrs_define
class CreateScanRequestRequest:
    """
    Attributes:
        kind (Literal['scan']):
        prompt (str):
        title (str | Unset):
        formats (list[str] | Unset):
    """

    kind: Literal["scan"]
    prompt: str
    title: str | Unset = UNSET
    formats: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        prompt = self.prompt

        title = self.title

        formats: list[str] | Unset = UNSET
        if not isinstance(self.formats, Unset):
            formats = self.formats

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "prompt": prompt,
            }
        )
        if title is not UNSET:
            field_dict["title"] = title
        if formats is not UNSET:
            field_dict["formats"] = formats

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["scan"], d.pop("kind"))
        if kind != "scan":
            raise ValueError(f"kind must match const 'scan', got '{kind}'")

        prompt = d.pop("prompt")

        title = d.pop("title", UNSET)

        formats = cast(list[str], d.pop("formats", UNSET))

        create_scan_request_request = cls(
            kind=kind,
            prompt=prompt,
            title=title,
            formats=formats,
        )

        create_scan_request_request.additional_properties = d
        return create_scan_request_request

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
