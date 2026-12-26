from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListDeviceProfilesResponseResultItemCodec")


@_attrs_define
class ListDeviceProfilesResponseResultItemCodec:
    """With deviceTypeId only.

    Attributes:
        deployed (str | Unset):
        deployed_at (datetime.datetime | None | Unset):
        current (bool | Unset):
    """

    deployed: str | Unset = UNSET
    deployed_at: datetime.datetime | None | Unset = UNSET
    current: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployed = self.deployed

        deployed_at: None | str | Unset
        if isinstance(self.deployed_at, Unset):
            deployed_at = UNSET
        elif isinstance(self.deployed_at, datetime.datetime):
            deployed_at = self.deployed_at.isoformat()
        else:
            deployed_at = self.deployed_at

        current = self.current

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if deployed is not UNSET:
            field_dict["deployed"] = deployed
        if deployed_at is not UNSET:
            field_dict["deployedAt"] = deployed_at
        if current is not UNSET:
            field_dict["current"] = current

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deployed = d.pop("deployed", UNSET)

        def _parse_deployed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deployed_at_type_0 = datetime.datetime.fromisoformat(data)

                return deployed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        deployed_at = _parse_deployed_at(d.pop("deployedAt", UNSET))

        current = d.pop("current", UNSET)

        list_device_profiles_response_result_item_codec = cls(
            deployed=deployed,
            deployed_at=deployed_at,
            current=current,
        )

        list_device_profiles_response_result_item_codec.additional_properties = d
        return list_device_profiles_response_result_item_codec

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
