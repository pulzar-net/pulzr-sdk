from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.page_context_entities import PageContextEntities


T = TypeVar("T", bound="PageContext")


@_attrs_define
class PageContext:
    """Where the person is in the console, so the assistant knows what "this" means.

    Attributes:
        path (str | Unset):
        entities (PageContextEntities | Unset):
    """

    path: str | Unset = UNSET
    entities: PageContextEntities | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        entities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.entities, Unset):
            entities = self.entities.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if path is not UNSET:
            field_dict["path"] = path
        if entities is not UNSET:
            field_dict["entities"] = entities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.page_context_entities import PageContextEntities  # noqa: PLC0415

        d = dict(src_dict)
        path = d.pop("path", UNSET)

        _entities = d.pop("entities", UNSET)
        entities: PageContextEntities | Unset
        if isinstance(_entities, Unset):
            entities = UNSET
        else:
            entities = PageContextEntities.from_dict(_entities)

        page_context = cls(
            path=path,
            entities=entities,
        )

        page_context.additional_properties = d
        return page_context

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
