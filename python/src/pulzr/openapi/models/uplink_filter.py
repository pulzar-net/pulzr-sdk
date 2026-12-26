from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.uplink_filter_op import UplinkFilterOp, check_uplink_filter_op
from ..types import UNSET, Unset

T = TypeVar("T", bound="UplinkFilter")


@_attrs_define
class UplinkFilter:
    """
    Attributes:
        field (str): A decoded field name.
        op (UplinkFilterOp | Unset):  Default: 'eq'.
        value (bool | float | str | Unset):
    """

    field: str
    op: UplinkFilterOp | Unset = "eq"
    value: bool | float | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        op: str | Unset = UNSET
        if not isinstance(self.op, Unset):
            op = self.op

        value: bool | float | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
            }
        )
        if op is not UNSET:
            field_dict["op"] = op
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = d.pop("field")

        _op = d.pop("op", UNSET)
        op: UplinkFilterOp | Unset
        if isinstance(_op, Unset):
            op = UNSET
        else:
            op = check_uplink_filter_op(_op)

        def _parse_value(data: object) -> bool | float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(bool | float | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        uplink_filter = cls(
            field=field,
            op=op,
            value=value,
        )

        uplink_filter.additional_properties = d
        return uplink_filter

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
