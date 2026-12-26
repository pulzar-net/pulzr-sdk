from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.field_spec_type import FieldSpecType, check_field_spec_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.field_bit_name import FieldBitName
    from ..models.field_value_name import FieldValueName


T = TypeVar("T", bound="FieldSpec")


@_attrs_define
class FieldSpec:
    """One decoded field. `quantity` and `channel` map it onto the canonical vocabulary (`GET /api/v1/quantities`).

    Attributes:
        type_ (FieldSpecType | Unset):
        unit (str | Unset): The unit the decoder emits. Empty when unitless.
        description (str | Unset):
        quantity (str | Unset):
        channel (str | Unset): Tells apart two fields of one quantity.
        values (list[FieldValueName] | Unset): What each number means, for a field that sends a status as a code. Pages
            draw the word and the color; the stored value stays the number.
        bits (list[FieldBitName] | Unset): The number read as flags, lowest bit 0. Not with `values`.
    """

    type_: FieldSpecType | Unset = UNSET
    unit: str | Unset = UNSET
    description: str | Unset = UNSET
    quantity: str | Unset = UNSET
    channel: str | Unset = UNSET
    values: list[FieldValueName] | Unset = UNSET
    bits: list[FieldBitName] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        unit = self.unit

        description = self.description

        quantity = self.quantity

        channel = self.channel

        values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item = values_item_data.to_dict()
                values.append(values_item)

        bits: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bits, Unset):
            bits = []
            for bits_item_data in self.bits:
                bits_item = bits_item_data.to_dict()
                bits.append(bits_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if unit is not UNSET:
            field_dict["unit"] = unit
        if description is not UNSET:
            field_dict["description"] = description
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if channel is not UNSET:
            field_dict["channel"] = channel
        if values is not UNSET:
            field_dict["values"] = values
        if bits is not UNSET:
            field_dict["bits"] = bits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.field_bit_name import FieldBitName  # noqa: PLC0415
        from ..models.field_value_name import FieldValueName  # noqa: PLC0415

        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: FieldSpecType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_field_spec_type(_type_)

        unit = d.pop("unit", UNSET)

        description = d.pop("description", UNSET)

        quantity = d.pop("quantity", UNSET)

        channel = d.pop("channel", UNSET)

        _values = d.pop("values", UNSET)
        values: list[FieldValueName] | Unset = UNSET
        if _values is not UNSET:
            values = []
            for values_item_data in _values:
                values_item = FieldValueName.from_dict(values_item_data)

                values.append(values_item)

        _bits = d.pop("bits", UNSET)
        bits: list[FieldBitName] | Unset = UNSET
        if _bits is not UNSET:
            bits = []
            for bits_item_data in _bits:
                bits_item = FieldBitName.from_dict(bits_item_data)

                bits.append(bits_item)

        field_spec = cls(
            type_=type_,
            unit=unit,
            description=description,
            quantity=quantity,
            channel=channel,
            values=values,
            bits=bits,
        )

        field_spec.additional_properties = d
        return field_spec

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
