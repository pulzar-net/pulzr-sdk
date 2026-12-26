from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.position_method import PositionMethod, check_position_method
from ..models.position_source import PositionSource, check_position_source
from ..types import UNSET, Unset

T = TypeVar("T", bound="Position")


@_attrs_define
class Position:
    """
    Attributes:
        latitude (float):
        longitude (float):
        source (PositionSource): `device`: the codec reported it. `manual`: set by hand (setDeviceLocation), with `time`
            and `setBy`. `solved`: placed from the gateways that heard it, with `accuracyM` and `method` (see
            getDeviceLocation). `gateway`: where the gateway that heard it stands.
        accuracy_m (float | Unset): Only on a `solved` position. About a one-sigma radius, in metres.
        method (PositionMethod | Unset): Only on a `solved` position.
        set_by (None | str | Unset): Only on a `manual` position. Who set it.
    """

    latitude: float
    longitude: float
    source: PositionSource
    accuracy_m: float | Unset = UNSET
    method: PositionMethod | Unset = UNSET
    set_by: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        latitude = self.latitude

        longitude = self.longitude

        source: str = self.source

        accuracy_m = self.accuracy_m

        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method

        set_by: None | str | Unset
        if isinstance(self.set_by, Unset):
            set_by = UNSET
        else:
            set_by = self.set_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "latitude": latitude,
                "longitude": longitude,
                "source": source,
            }
        )
        if accuracy_m is not UNSET:
            field_dict["accuracyM"] = accuracy_m
        if method is not UNSET:
            field_dict["method"] = method
        if set_by is not UNSET:
            field_dict["setBy"] = set_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        latitude = d.pop("latitude")

        longitude = d.pop("longitude")

        source = check_position_source(d.pop("source"))

        accuracy_m = d.pop("accuracyM", UNSET)

        _method = d.pop("method", UNSET)
        method: PositionMethod | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = check_position_method(_method)

        def _parse_set_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        set_by = _parse_set_by(d.pop("setBy", UNSET))

        position = cls(
            latitude=latitude,
            longitude=longitude,
            source=source,
            accuracy_m=accuracy_m,
            method=method,
            set_by=set_by,
        )

        position.additional_properties = d
        return position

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
