from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.field_bit_name import FieldBitName
    from ..models.field_value_name import FieldValueName


T = TypeVar("T", bound="DeviceField")


@_attrs_define
class DeviceField:
    """
    Attributes:
        field (str):
        value (Any): As the codec emitted it, from the latest uplink.
        unit (None | str):
        description (None | str):
        undeclared (bool): The codec emits it; the device type does not declare it.
        show (None | str): How the device type says to draw it; null when it says nothing.
        label (None | str):
        invert (bool):
        favorite (bool):
        values (list[FieldValueName] | None | Unset): What its numbers mean, from the type's field schema; null when it
            says nothing.
        bits (list[FieldBitName] | None | Unset): Its number read as flags, from the type's field schema; null when it
            says nothing.
    """

    field: str
    value: Any
    unit: None | str
    description: None | str
    undeclared: bool
    show: None | str
    label: None | str
    invert: bool
    favorite: bool
    values: list[FieldValueName] | None | Unset = UNSET
    bits: list[FieldBitName] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        value = self.value

        unit: None | str
        unit = self.unit

        description: None | str
        description = self.description

        undeclared = self.undeclared

        show: None | str
        show = self.show

        label: None | str
        label = self.label

        invert = self.invert

        favorite = self.favorite

        values: list[dict[str, Any]] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, list):
            values = []
            for values_type_0_item_data in self.values:
                values_type_0_item = values_type_0_item_data.to_dict()
                values.append(values_type_0_item)

        else:
            values = self.values

        bits: list[dict[str, Any]] | None | Unset
        if isinstance(self.bits, Unset):
            bits = UNSET
        elif isinstance(self.bits, list):
            bits = []
            for bits_type_0_item_data in self.bits:
                bits_type_0_item = bits_type_0_item_data.to_dict()
                bits.append(bits_type_0_item)

        else:
            bits = self.bits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
                "value": value,
                "unit": unit,
                "description": description,
                "undeclared": undeclared,
                "show": show,
                "label": label,
                "invert": invert,
                "favorite": favorite,
            }
        )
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
        field = d.pop("field")

        value = d.pop("value")

        def _parse_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unit = _parse_unit(d.pop("unit"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        undeclared = d.pop("undeclared")

        def _parse_show(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        show = _parse_show(d.pop("show"))

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))

        invert = d.pop("invert")

        favorite = d.pop("favorite")

        def _parse_values(data: object) -> list[FieldValueName] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = []
                _values_type_0 = data
                for values_type_0_item_data in _values_type_0:
                    values_type_0_item = FieldValueName.from_dict(
                        values_type_0_item_data
                    )

                    values_type_0.append(values_type_0_item)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FieldValueName] | None | Unset, data)

        values = _parse_values(d.pop("values", UNSET))

        def _parse_bits(data: object) -> list[FieldBitName] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                bits_type_0 = []
                _bits_type_0 = data
                for bits_type_0_item_data in _bits_type_0:
                    bits_type_0_item = FieldBitName.from_dict(bits_type_0_item_data)

                    bits_type_0.append(bits_type_0_item)

                return bits_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FieldBitName] | None | Unset, data)

        bits = _parse_bits(d.pop("bits", UNSET))

        device_field = cls(
            field=field,
            value=value,
            unit=unit,
            description=description,
            undeclared=undeclared,
            show=show,
            label=label,
            invert=invert,
            favorite=favorite,
            values=values,
            bits=bits,
        )

        device_field.additional_properties = d
        return device_field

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
