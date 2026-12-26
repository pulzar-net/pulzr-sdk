from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.library_pin_revisions_item import LibraryPinRevisionsItem


T = TypeVar("T", bound="LibraryPin")


@_attrs_define
class LibraryPin:
    """
    Attributes:
        library (str | Unset):
        version (str | Unset):
        model (str | Unset):
        commit (str | Unset):
        imported_at (datetime.datetime | Unset):
        imported_by (None | str | Unset):
        latest_version (None | str | Unset):
        checked_at (datetime.datetime | None | Unset):
        update_available (bool | Unset):
        auto_update (bool | Unset):
        revisions (list[LibraryPinRevisionsItem] | Unset):
    """

    library: str | Unset = UNSET
    version: str | Unset = UNSET
    model: str | Unset = UNSET
    commit: str | Unset = UNSET
    imported_at: datetime.datetime | Unset = UNSET
    imported_by: None | str | Unset = UNSET
    latest_version: None | str | Unset = UNSET
    checked_at: datetime.datetime | None | Unset = UNSET
    update_available: bool | Unset = UNSET
    auto_update: bool | Unset = UNSET
    revisions: list[LibraryPinRevisionsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        library = self.library

        version = self.version

        model = self.model

        commit = self.commit

        imported_at: str | Unset = UNSET
        if not isinstance(self.imported_at, Unset):
            imported_at = self.imported_at.isoformat()

        imported_by: None | str | Unset
        if isinstance(self.imported_by, Unset):
            imported_by = UNSET
        else:
            imported_by = self.imported_by

        latest_version: None | str | Unset
        if isinstance(self.latest_version, Unset):
            latest_version = UNSET
        else:
            latest_version = self.latest_version

        checked_at: None | str | Unset
        if isinstance(self.checked_at, Unset):
            checked_at = UNSET
        elif isinstance(self.checked_at, datetime.datetime):
            checked_at = self.checked_at.isoformat()
        else:
            checked_at = self.checked_at

        update_available = self.update_available

        auto_update = self.auto_update

        revisions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.revisions, Unset):
            revisions = []
            for revisions_item_data in self.revisions:
                revisions_item = revisions_item_data.to_dict()
                revisions.append(revisions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if library is not UNSET:
            field_dict["library"] = library
        if version is not UNSET:
            field_dict["version"] = version
        if model is not UNSET:
            field_dict["model"] = model
        if commit is not UNSET:
            field_dict["commit"] = commit
        if imported_at is not UNSET:
            field_dict["importedAt"] = imported_at
        if imported_by is not UNSET:
            field_dict["importedBy"] = imported_by
        if latest_version is not UNSET:
            field_dict["latestVersion"] = latest_version
        if checked_at is not UNSET:
            field_dict["checkedAt"] = checked_at
        if update_available is not UNSET:
            field_dict["updateAvailable"] = update_available
        if auto_update is not UNSET:
            field_dict["autoUpdate"] = auto_update
        if revisions is not UNSET:
            field_dict["revisions"] = revisions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.library_pin_revisions_item import LibraryPinRevisionsItem  # noqa: PLC0415

        d = dict(src_dict)
        library = d.pop("library", UNSET)

        version = d.pop("version", UNSET)

        model = d.pop("model", UNSET)

        commit = d.pop("commit", UNSET)

        _imported_at = d.pop("importedAt", UNSET)
        imported_at: datetime.datetime | Unset
        if isinstance(_imported_at, Unset):
            imported_at = UNSET
        else:
            imported_at = datetime.datetime.fromisoformat(_imported_at)

        def _parse_imported_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        imported_by = _parse_imported_by(d.pop("importedBy", UNSET))

        def _parse_latest_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        latest_version = _parse_latest_version(d.pop("latestVersion", UNSET))

        def _parse_checked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_at_type_0 = datetime.datetime.fromisoformat(data)

                return checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        checked_at = _parse_checked_at(d.pop("checkedAt", UNSET))

        update_available = d.pop("updateAvailable", UNSET)

        auto_update = d.pop("autoUpdate", UNSET)

        _revisions = d.pop("revisions", UNSET)
        revisions: list[LibraryPinRevisionsItem] | Unset = UNSET
        if _revisions is not UNSET:
            revisions = []
            for revisions_item_data in _revisions:
                revisions_item = LibraryPinRevisionsItem.from_dict(revisions_item_data)

                revisions.append(revisions_item)

        library_pin = cls(
            library=library,
            version=version,
            model=model,
            commit=commit,
            imported_at=imported_at,
            imported_by=imported_by,
            latest_version=latest_version,
            checked_at=checked_at,
            update_available=update_available,
            auto_update=auto_update,
            revisions=revisions,
        )

        library_pin.additional_properties = d
        return library_pin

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
