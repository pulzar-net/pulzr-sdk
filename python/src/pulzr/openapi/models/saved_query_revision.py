from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.saved_query_revision_query import SavedQueryRevisionQuery


T = TypeVar("T", bound="SavedQueryRevision")


@_attrs_define
class SavedQueryRevision:
    """
    Attributes:
        query (SavedQueryRevisionQuery):
        text (str | Unset):
        description (None | str | Unset):
        message (str | Unset):  Default: 'Edited'.
    """

    query: SavedQueryRevisionQuery
    text: str | Unset = UNSET
    description: None | str | Unset = UNSET
    message: str | Unset = "Edited"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query = self.query.to_dict()

        text = self.text

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "query": query,
            }
        )
        if text is not UNSET:
            field_dict["text"] = text
        if description is not UNSET:
            field_dict["description"] = description
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.saved_query_revision_query import SavedQueryRevisionQuery  # noqa: PLC0415

        d = dict(src_dict)
        query = SavedQueryRevisionQuery.from_dict(d.pop("query"))

        text = d.pop("text", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        message = d.pop("message", UNSET)

        saved_query_revision = cls(
            query=query,
            text=text,
            description=description,
            message=message,
        )

        saved_query_revision.additional_properties = d
        return saved_query_revision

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
