from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.basic_station_credential_issued_via import (
    BasicStationCredentialIssuedVia,
    check_basic_station_credential_issued_via,
)
from ..models.basic_station_credential_kind import (
    BasicStationCredentialKind,
    check_basic_station_credential_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="BasicStationCredential")


@_attrs_define
class BasicStationCredential:
    """
    Attributes:
        version (int | Unset):
        kind (BasicStationCredentialKind | Unset):
        issued_at (datetime.datetime | Unset):
        issued_via (BasicStationCredentialIssuedVia | Unset):
        not_after (datetime.datetime | None | Unset):
        id (str | Unset): The first 12 characters of the fingerprint or hash, to match a file against.
        pending (BasicStationCredential | None | Unset): Delivered over CUPS and not yet used.
    """

    version: int | Unset = UNSET
    kind: BasicStationCredentialKind | Unset = UNSET
    issued_at: datetime.datetime | Unset = UNSET
    issued_via: BasicStationCredentialIssuedVia | Unset = UNSET
    not_after: datetime.datetime | None | Unset = UNSET
    id: str | Unset = UNSET
    pending: BasicStationCredential | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        issued_at: str | Unset = UNSET
        if not isinstance(self.issued_at, Unset):
            issued_at = self.issued_at.isoformat()

        issued_via: str | Unset = UNSET
        if not isinstance(self.issued_via, Unset):
            issued_via = self.issued_via

        not_after: None | str | Unset
        if isinstance(self.not_after, Unset):
            not_after = UNSET
        elif isinstance(self.not_after, datetime.datetime):
            not_after = self.not_after.isoformat()
        else:
            not_after = self.not_after

        id = self.id

        pending: dict[str, Any] | None | Unset
        if isinstance(self.pending, Unset):
            pending = UNSET
        elif isinstance(self.pending, BasicStationCredential):
            pending = self.pending.to_dict()
        else:
            pending = self.pending

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if version is not UNSET:
            field_dict["version"] = version
        if kind is not UNSET:
            field_dict["kind"] = kind
        if issued_at is not UNSET:
            field_dict["issuedAt"] = issued_at
        if issued_via is not UNSET:
            field_dict["issuedVia"] = issued_via
        if not_after is not UNSET:
            field_dict["notAfter"] = not_after
        if id is not UNSET:
            field_dict["id"] = id
        if pending is not UNSET:
            field_dict["pending"] = pending

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: BasicStationCredentialKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_basic_station_credential_kind(_kind)

        _issued_at = d.pop("issuedAt", UNSET)
        issued_at: datetime.datetime | Unset
        if isinstance(_issued_at, Unset):
            issued_at = UNSET
        else:
            issued_at = datetime.datetime.fromisoformat(_issued_at)

        _issued_via = d.pop("issuedVia", UNSET)
        issued_via: BasicStationCredentialIssuedVia | Unset
        if isinstance(_issued_via, Unset):
            issued_via = UNSET
        else:
            issued_via = check_basic_station_credential_issued_via(_issued_via)

        def _parse_not_after(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                not_after_type_0 = datetime.datetime.fromisoformat(data)

                return not_after_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        not_after = _parse_not_after(d.pop("notAfter", UNSET))

        id = d.pop("id", UNSET)

        def _parse_pending(data: object) -> BasicStationCredential | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pending_type_0 = BasicStationCredential.from_dict(data)

                return pending_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BasicStationCredential | None | Unset, data)

        pending = _parse_pending(d.pop("pending", UNSET))

        basic_station_credential = cls(
            version=version,
            kind=kind,
            issued_at=issued_at,
            issued_via=issued_via,
            not_after=not_after,
            id=id,
            pending=pending,
        )

        basic_station_credential.additional_properties = d
        return basic_station_credential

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
