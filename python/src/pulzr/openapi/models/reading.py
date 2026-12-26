from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Reading")


@_attrs_define
class Reading:
    """
    Attributes:
        key (str): `quantity` or `quantity.channel`.
        quantity (str):
        channel (None | str):
        label (str):
        value (bool | float):
        unit (str):
        field (str): The decoded field it came from.
        time (datetime.datetime):
    """

    key: str
    quantity: str
    channel: None | str
    label: str
    value: bool | float
    unit: str
    field: str
    time: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        quantity = self.quantity

        channel: None | str
        channel = self.channel

        label = self.label

        value: bool | float
        value = self.value

        unit = self.unit

        field = self.field

        time = self.time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "quantity": quantity,
                "channel": channel,
                "label": label,
                "value": value,
                "unit": unit,
                "field": field,
                "time": time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        quantity = d.pop("quantity")

        def _parse_channel(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel = _parse_channel(d.pop("channel"))

        label = d.pop("label")

        def _parse_value(data: object) -> bool | float:
            return cast(bool | float, data)

        value = _parse_value(d.pop("value"))

        unit = d.pop("unit")

        field = d.pop("field")

        time = datetime.datetime.fromisoformat(d.pop("time"))

        reading = cls(
            key=key,
            quantity=quantity,
            channel=channel,
            label=label,
            value=value,
            unit=unit,
            field=field,
            time=time,
        )

        reading.additional_properties = d
        return reading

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
