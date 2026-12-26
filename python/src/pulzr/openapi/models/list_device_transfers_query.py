from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_device_transfers_query_direction import (
    ListDeviceTransfersQueryDirection,
    check_list_device_transfers_query_direction,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListDeviceTransfersQuery")


@_attrs_define
class ListDeviceTransfersQuery:
    """
    Attributes:
        direction (ListDeviceTransfersQueryDirection | Unset):
        status (str | Unset): `open` for offers undecided, or one state.
    """

    direction: ListDeviceTransfersQueryDirection | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if direction is not UNSET:
            field_dict["direction"] = direction
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _direction = d.pop("direction", UNSET)
        direction: ListDeviceTransfersQueryDirection | Unset
        if isinstance(_direction, Unset):
            direction = UNSET
        else:
            direction = check_list_device_transfers_query_direction(_direction)

        status = d.pop("status", UNSET)

        list_device_transfers_query = cls(
            direction=direction,
            status=status,
        )

        list_device_transfers_query.additional_properties = d
        return list_device_transfers_query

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
