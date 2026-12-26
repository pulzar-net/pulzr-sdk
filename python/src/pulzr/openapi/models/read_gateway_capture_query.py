from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.read_gateway_capture_query_view import (
    ReadGatewayCaptureQueryView,
    check_read_gateway_capture_query_view,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReadGatewayCaptureQuery")


@_attrs_define
class ReadGatewayCaptureQuery:
    """
    Attributes:
        view (ReadGatewayCaptureQueryView | Unset):
        limit (int | Unset):
        hex_ (bool | Unset):
    """

    view: ReadGatewayCaptureQueryView | Unset = UNSET
    limit: int | Unset = UNSET
    hex_: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        view: str | Unset = UNSET
        if not isinstance(self.view, Unset):
            view = self.view

        limit = self.limit

        hex_ = self.hex_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if view is not UNSET:
            field_dict["view"] = view
        if limit is not UNSET:
            field_dict["limit"] = limit
        if hex_ is not UNSET:
            field_dict["hex"] = hex_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _view = d.pop("view", UNSET)
        view: ReadGatewayCaptureQueryView | Unset
        if isinstance(_view, Unset):
            view = UNSET
        else:
            view = check_read_gateway_capture_query_view(_view)

        limit = d.pop("limit", UNSET)

        hex_ = d.pop("hex", UNSET)

        read_gateway_capture_query = cls(
            view=view,
            limit=limit,
            hex_=hex_,
        )

        read_gateway_capture_query.additional_properties = d
        return read_gateway_capture_query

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
