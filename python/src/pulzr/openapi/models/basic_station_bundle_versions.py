from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BasicStationBundleVersions")


@_attrs_define
class BasicStationBundleVersions:
    """
    Attributes:
        cups (int | Unset):
        tc (int | Unset):
    """

    cups: int | Unset = UNSET
    tc: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cups = self.cups

        tc = self.tc

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cups is not UNSET:
            field_dict["cups"] = cups
        if tc is not UNSET:
            field_dict["tc"] = tc

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cups = d.pop("cups", UNSET)

        tc = d.pop("tc", UNSET)

        basic_station_bundle_versions = cls(
            cups=cups,
            tc=tc,
        )

        basic_station_bundle_versions.additional_properties = d
        return basic_station_bundle_versions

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
