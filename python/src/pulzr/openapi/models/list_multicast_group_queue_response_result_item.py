from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListMulticastGroupQueueResponseResultItem")


@_attrs_define
class ListMulticastGroupQueueResponseResultItem:
    """
    Attributes:
        f_cnt (int | Unset):
        f_port (int | Unset):
        data (str | Unset):
        expires_at (None | str | Unset):
    """

    f_cnt: int | Unset = UNSET
    f_port: int | Unset = UNSET
    data: str | Unset = UNSET
    expires_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        f_cnt = self.f_cnt

        f_port = self.f_port

        data = self.data

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if f_cnt is not UNSET:
            field_dict["fCnt"] = f_cnt
        if f_port is not UNSET:
            field_dict["fPort"] = f_port
        if data is not UNSET:
            field_dict["data"] = data
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        f_cnt = d.pop("fCnt", UNSET)

        f_port = d.pop("fPort", UNSET)

        data = d.pop("data", UNSET)

        def _parse_expires_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))

        list_multicast_group_queue_response_result_item = cls(
            f_cnt=f_cnt,
            f_port=f_port,
            data=data,
            expires_at=expires_at,
        )

        list_multicast_group_queue_response_result_item.additional_properties = d
        return list_multicast_group_queue_response_result_item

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
