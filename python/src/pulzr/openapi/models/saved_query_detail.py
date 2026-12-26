from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.saved_query_detail_query_type_0 import SavedQueryDetailQueryType0


T = TypeVar("T", bound="SavedQueryDetail")


@_attrs_define
class SavedQueryDetail:
    """
    Attributes:
        id (UUID):
        name (str):
        description (None | str):
        created_by (None | str):
        updated_at (datetime.datetime):
        latest (None | str): Short id of the newest revision, in the list; null elsewhere.
        query (None | SavedQueryDetailQueryType0): An explore body.
        text (str):
        shared (bool | Unset): The organization's, or false for its saver's own. Only an org admin sets it.
        owner_sub (None | str | Unset): The account id it belongs to when it is not the organization's.
        commit (str | Unset): Absent when nothing was committed.
    """

    id: UUID
    name: str
    description: None | str
    created_by: None | str
    updated_at: datetime.datetime
    latest: None | str
    query: None | SavedQueryDetailQueryType0
    text: str
    shared: bool | Unset = UNSET
    owner_sub: None | str | Unset = UNSET
    commit: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.saved_query_detail_query_type_0 import SavedQueryDetailQueryType0  # noqa: PLC0415

        id = str(self.id)

        name = self.name

        description: None | str
        description = self.description

        created_by: None | str
        created_by = self.created_by

        updated_at = self.updated_at.isoformat()

        latest: None | str
        latest = self.latest

        query: dict[str, Any] | None
        if isinstance(self.query, SavedQueryDetailQueryType0):
            query = self.query.to_dict()
        else:
            query = self.query

        text = self.text

        shared = self.shared

        owner_sub: None | str | Unset
        if isinstance(self.owner_sub, Unset):
            owner_sub = UNSET
        else:
            owner_sub = self.owner_sub

        commit = self.commit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "createdBy": created_by,
                "updatedAt": updated_at,
                "latest": latest,
                "query": query,
                "text": text,
            }
        )
        if shared is not UNSET:
            field_dict["shared"] = shared
        if owner_sub is not UNSET:
            field_dict["ownerSub"] = owner_sub
        if commit is not UNSET:
            field_dict["commit"] = commit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.saved_query_detail_query_type_0 import SavedQueryDetailQueryType0  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_created_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_by = _parse_created_by(d.pop("createdBy"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        def _parse_latest(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        latest = _parse_latest(d.pop("latest"))

        def _parse_query(data: object) -> None | SavedQueryDetailQueryType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                query_type_0 = SavedQueryDetailQueryType0.from_dict(data)

                return query_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SavedQueryDetailQueryType0, data)

        query = _parse_query(d.pop("query"))

        text = d.pop("text")

        shared = d.pop("shared", UNSET)

        def _parse_owner_sub(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_sub = _parse_owner_sub(d.pop("ownerSub", UNSET))

        commit = d.pop("commit", UNSET)

        saved_query_detail = cls(
            id=id,
            name=name,
            description=description,
            created_by=created_by,
            updated_at=updated_at,
            latest=latest,
            query=query,
            text=text,
            shared=shared,
            owner_sub=owner_sub,
            commit=commit,
        )

        saved_query_detail.additional_properties = d
        return saved_query_detail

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
