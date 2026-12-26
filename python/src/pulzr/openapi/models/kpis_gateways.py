from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="KpisGateways")


@_attrs_define
class KpisGateways:
    """Null for a caller narrowed to some applications -- a member by their roles, or a limited key -- whose devices and
    activity are counted from those applications only.

        Attributes:
            total (int | Unset):
            online (int | Unset):
            offline (int | Unset):
            never_seen (int | Unset):
    """

    total: int | Unset = UNSET
    online: int | Unset = UNSET
    offline: int | Unset = UNSET
    never_seen: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total = self.total

        online = self.online

        offline = self.offline

        never_seen = self.never_seen

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if total is not UNSET:
            field_dict["total"] = total
        if online is not UNSET:
            field_dict["online"] = online
        if offline is not UNSET:
            field_dict["offline"] = offline
        if never_seen is not UNSET:
            field_dict["neverSeen"] = never_seen

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        online = d.pop("online", UNSET)

        offline = d.pop("offline", UNSET)

        never_seen = d.pop("neverSeen", UNSET)

        kpis_gateways = cls(
            total=total,
            online=online,
            offline=offline,
            never_seen=never_seen,
        )

        kpis_gateways.additional_properties = d
        return kpis_gateways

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
