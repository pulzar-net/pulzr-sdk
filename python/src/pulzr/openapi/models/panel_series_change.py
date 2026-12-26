from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PanelSeriesChange")


@_attrs_define
class PanelSeriesChange:
    """
    Attributes:
        t (datetime.datetime | Unset):
        bucket (datetime.datetime | Unset):
        field (str | Unset):
        series (str | Unset):
        from_ (float | Unset):
        to (float | Unset):
    """

    t: datetime.datetime | Unset = UNSET
    bucket: datetime.datetime | Unset = UNSET
    field: str | Unset = UNSET
    series: str | Unset = UNSET
    from_: float | Unset = UNSET
    to: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        t: str | Unset = UNSET
        if not isinstance(self.t, Unset):
            t = self.t.isoformat()

        bucket: str | Unset = UNSET
        if not isinstance(self.bucket, Unset):
            bucket = self.bucket.isoformat()

        field = self.field

        series = self.series

        from_ = self.from_

        to = self.to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if t is not UNSET:
            field_dict["t"] = t
        if bucket is not UNSET:
            field_dict["bucket"] = bucket
        if field is not UNSET:
            field_dict["field"] = field
        if series is not UNSET:
            field_dict["series"] = series
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _t = d.pop("t", UNSET)
        t: datetime.datetime | Unset
        if isinstance(_t, Unset):
            t = UNSET
        else:
            t = datetime.datetime.fromisoformat(_t)

        _bucket = d.pop("bucket", UNSET)
        bucket: datetime.datetime | Unset
        if isinstance(_bucket, Unset):
            bucket = UNSET
        else:
            bucket = datetime.datetime.fromisoformat(_bucket)

        field = d.pop("field", UNSET)

        series = d.pop("series", UNSET)

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        panel_series_change = cls(
            t=t,
            bucket=bucket,
            field=field,
            series=series,
            from_=from_,
            to=to,
        )

        panel_series_change.additional_properties = d
        return panel_series_change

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
