from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.generate_query_request_current_query import (
        GenerateQueryRequestCurrentQuery,
    )


T = TypeVar("T", bound="GenerateQueryRequest")


@_attrs_define
class GenerateQueryRequest:
    """
    Attributes:
        prompt (str):
        current_query (GenerateQueryRequestCurrentQuery | Unset): The query on screen, to refine rather than start over.
    """

    prompt: str
    current_query: GenerateQueryRequestCurrentQuery | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        prompt = self.prompt

        current_query: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_query, Unset):
            current_query = self.current_query.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "prompt": prompt,
            }
        )
        if current_query is not UNSET:
            field_dict["currentQuery"] = current_query

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generate_query_request_current_query import (
            GenerateQueryRequestCurrentQuery,  # noqa: PLC0415
        )

        d = dict(src_dict)
        prompt = d.pop("prompt")

        _current_query = d.pop("currentQuery", UNSET)
        current_query: GenerateQueryRequestCurrentQuery | Unset
        if isinstance(_current_query, Unset):
            current_query = UNSET
        else:
            current_query = GenerateQueryRequestCurrentQuery.from_dict(_current_query)

        generate_query_request = cls(
            prompt=prompt,
            current_query=current_query,
        )

        generate_query_request.additional_properties = d
        return generate_query_request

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
