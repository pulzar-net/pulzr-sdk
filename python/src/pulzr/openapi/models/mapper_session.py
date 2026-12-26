from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mapper_session_recent_item import MapperSessionRecentItem


T = TypeVar("T", bound="MapperSession")


@_attrs_define
class MapperSession:
    """
    Attributes:
        id (UUID | Unset):
        dev_eui (str | Unset):
        started_by (None | str | Unset):
        started_at (datetime.datetime | Unset):
        ended_at (datetime.datetime | None | Unset):
        last_fix_at (datetime.datetime | None | Unset):
        fixes (int | Unset):
        samples (int | Unset):
        mine (bool | Unset): Whether the caller started it, and so may add to it.
        recent (list[MapperSessionRecentItem] | Unset):
    """

    id: UUID | Unset = UNSET
    dev_eui: str | Unset = UNSET
    started_by: None | str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    ended_at: datetime.datetime | None | Unset = UNSET
    last_fix_at: datetime.datetime | None | Unset = UNSET
    fixes: int | Unset = UNSET
    samples: int | Unset = UNSET
    mine: bool | Unset = UNSET
    recent: list[MapperSessionRecentItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        dev_eui = self.dev_eui

        started_by: None | str | Unset
        if isinstance(self.started_by, Unset):
            started_by = UNSET
        else:
            started_by = self.started_by

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        ended_at: None | str | Unset
        if isinstance(self.ended_at, Unset):
            ended_at = UNSET
        elif isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        last_fix_at: None | str | Unset
        if isinstance(self.last_fix_at, Unset):
            last_fix_at = UNSET
        elif isinstance(self.last_fix_at, datetime.datetime):
            last_fix_at = self.last_fix_at.isoformat()
        else:
            last_fix_at = self.last_fix_at

        fixes = self.fixes

        samples = self.samples

        mine = self.mine

        recent: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.recent, Unset):
            recent = []
            for recent_item_data in self.recent:
                recent_item = recent_item_data.to_dict()
                recent.append(recent_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if dev_eui is not UNSET:
            field_dict["devEui"] = dev_eui
        if started_by is not UNSET:
            field_dict["startedBy"] = started_by
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if ended_at is not UNSET:
            field_dict["endedAt"] = ended_at
        if last_fix_at is not UNSET:
            field_dict["lastFixAt"] = last_fix_at
        if fixes is not UNSET:
            field_dict["fixes"] = fixes
        if samples is not UNSET:
            field_dict["samples"] = samples
        if mine is not UNSET:
            field_dict["mine"] = mine
        if recent is not UNSET:
            field_dict["recent"] = recent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mapper_session_recent_item import MapperSessionRecentItem  # noqa: PLC0415

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        dev_eui = d.pop("devEui", UNSET)

        def _parse_started_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        started_by = _parse_started_by(d.pop("startedBy", UNSET))

        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)

        def _parse_ended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        ended_at = _parse_ended_at(d.pop("endedAt", UNSET))

        def _parse_last_fix_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_fix_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_fix_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_fix_at = _parse_last_fix_at(d.pop("lastFixAt", UNSET))

        fixes = d.pop("fixes", UNSET)

        samples = d.pop("samples", UNSET)

        mine = d.pop("mine", UNSET)

        _recent = d.pop("recent", UNSET)
        recent: list[MapperSessionRecentItem] | Unset = UNSET
        if _recent is not UNSET:
            recent = []
            for recent_item_data in _recent:
                recent_item = MapperSessionRecentItem.from_dict(recent_item_data)

                recent.append(recent_item)

        mapper_session = cls(
            id=id,
            dev_eui=dev_eui,
            started_by=started_by,
            started_at=started_at,
            ended_at=ended_at,
            last_fix_at=last_fix_at,
            fixes=fixes,
            samples=samples,
            mine=mine,
            recent=recent,
        )

        mapper_session.additional_properties = d
        return mapper_session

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
