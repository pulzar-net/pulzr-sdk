from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EventReading")


@_attrs_define
class EventReading:
    """One reading, from the device type's mapping when the uplink arrived (/docs/readings).

    Attributes:
        quantity (str):
        channel (None | str):
        value (bool | float):
        unit (str):
        field (str): The codec field it came from.
    """

    quantity: str
    channel: None | str
    value: bool | float
    unit: str
    field: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quantity = self.quantity

        channel: None | str
        channel = self.channel

        value: bool | float
        value = self.value

        unit = self.unit

        field = self.field

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "quantity": quantity,
                "channel": channel,
                "value": value,
                "unit": unit,
                "field": field,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quantity = d.pop("quantity")

        def _parse_channel(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel = _parse_channel(d.pop("channel"))

        def _parse_value(data: object) -> bool | float:
            return cast(bool | float, data)

        value = _parse_value(d.pop("value"))

        unit = d.pop("unit")

        field = d.pop("field")

        event_reading = cls(
            quantity=quantity,
            channel=channel,
            value=value,
            unit=unit,
            field=field,
        )

        event_reading.additional_properties = d
        return event_reading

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
