from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_phone_requests_response_list_phone_requests_response_item_kind import (
    ListPhoneRequestsResponseListPhoneRequestsResponseItemKind,
    check_list_phone_requests_response_list_phone_requests_response_item_kind,
)
from ..models.list_phone_requests_response_list_phone_requests_response_item_source import (
    ListPhoneRequestsResponseListPhoneRequestsResponseItemSource,
    check_list_phone_requests_response_list_phone_requests_response_item_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_phone_requests_response_list_phone_requests_response_item_payload import (
        ListPhoneRequestsResponseListPhoneRequestsResponseItemPayload,
    )


T = TypeVar("T", bound="ListPhoneRequestsResponseListPhoneRequestsResponseItem")


@_attrs_define
class ListPhoneRequestsResponseListPhoneRequestsResponseItem:
    """
    Attributes:
        id (UUID | Unset):
        kind (ListPhoneRequestsResponseListPhoneRequestsResponseItemKind | Unset):
        source (ListPhoneRequestsResponseListPhoneRequestsResponseItemSource | Unset):
        source_ref (None | str | Unset): The command or sign-in it belongs to.
        title (str | Unset):
        payload (ListPhoneRequestsResponseListPhoneRequestsResponseItemPayload | Unset):
        created_at (datetime.datetime | Unset):
        expires_at (datetime.datetime | Unset):
    """

    id: UUID | Unset = UNSET
    kind: ListPhoneRequestsResponseListPhoneRequestsResponseItemKind | Unset = UNSET
    source: ListPhoneRequestsResponseListPhoneRequestsResponseItemSource | Unset = UNSET
    source_ref: None | str | Unset = UNSET
    title: str | Unset = UNSET
    payload: ListPhoneRequestsResponseListPhoneRequestsResponseItemPayload | Unset = (
        UNSET
    )
    created_at: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        source_ref: None | str | Unset
        if isinstance(self.source_ref, Unset):
            source_ref = UNSET
        else:
            source_ref = self.source_ref

        title = self.title

        payload: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payload, Unset):
            payload = self.payload.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if source is not UNSET:
            field_dict["source"] = source
        if source_ref is not UNSET:
            field_dict["sourceRef"] = source_ref
        if title is not UNSET:
            field_dict["title"] = title
        if payload is not UNSET:
            field_dict["payload"] = payload
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_phone_requests_response_list_phone_requests_response_item_payload import (
            ListPhoneRequestsResponseListPhoneRequestsResponseItemPayload,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        _kind = d.pop("kind", UNSET)
        kind: ListPhoneRequestsResponseListPhoneRequestsResponseItemKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_list_phone_requests_response_list_phone_requests_response_item_kind(
                _kind
            )

        _source = d.pop("source", UNSET)
        source: ListPhoneRequestsResponseListPhoneRequestsResponseItemSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_list_phone_requests_response_list_phone_requests_response_item_source(
                _source
            )

        def _parse_source_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_ref = _parse_source_ref(d.pop("sourceRef", UNSET))

        title = d.pop("title", UNSET)

        _payload = d.pop("payload", UNSET)
        payload: ListPhoneRequestsResponseListPhoneRequestsResponseItemPayload | Unset
        if isinstance(_payload, Unset):
            payload = UNSET
        else:
            payload = (
                ListPhoneRequestsResponseListPhoneRequestsResponseItemPayload.from_dict(
                    _payload
                )
            )

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        list_phone_requests_response_list_phone_requests_response_item = cls(
            id=id,
            kind=kind,
            source=source,
            source_ref=source_ref,
            title=title,
            payload=payload,
            created_at=created_at,
            expires_at=expires_at,
        )

        list_phone_requests_response_list_phone_requests_response_item.additional_properties = d
        return list_phone_requests_response_list_phone_requests_response_item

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
