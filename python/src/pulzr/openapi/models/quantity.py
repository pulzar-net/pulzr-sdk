from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.quantity_kind import QuantityKind, check_quantity_kind

if TYPE_CHECKING:
    from ..models.quantity_device_type import QuantityDeviceType


T = TypeVar("T", bound="Quantity")


@_attrs_define
class Quantity:
    """
    Attributes:
        id (str):
        label (str):
        unit (str): Canonical unit; empty for booleans and counts.
        senml (str): The canonical unit's symbol in the IANA SenML units registry (Cel for °C); empty where the registry
            has none.
        kind (QuantityKind):
        description (str):
        units (list[str]): Accepted spellings in a field schema.
        unit_optional (bool): A field with no unit is accepted.
        devices (int): This org's devices whose type maps the quantity.
        device_types (list[QuantityDeviceType]):
    """

    id: str
    label: str
    unit: str
    senml: str
    kind: QuantityKind
    description: str
    units: list[str]
    unit_optional: bool
    devices: int
    device_types: list[QuantityDeviceType]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        label = self.label

        unit = self.unit

        senml = self.senml

        kind: str = self.kind

        description = self.description

        units = self.units

        unit_optional = self.unit_optional

        devices = self.devices

        device_types = []
        for device_types_item_data in self.device_types:
            device_types_item = device_types_item_data.to_dict()
            device_types.append(device_types_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "label": label,
                "unit": unit,
                "senml": senml,
                "kind": kind,
                "description": description,
                "units": units,
                "unitOptional": unit_optional,
                "devices": devices,
                "deviceTypes": device_types,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.quantity_device_type import QuantityDeviceType  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        label = d.pop("label")

        unit = d.pop("unit")

        senml = d.pop("senml")

        kind = check_quantity_kind(d.pop("kind"))

        description = d.pop("description")

        units = cast(list[str], d.pop("units"))

        unit_optional = d.pop("unitOptional")

        devices = d.pop("devices")

        device_types = []
        _device_types = d.pop("deviceTypes")
        for device_types_item_data in _device_types:
            device_types_item = QuantityDeviceType.from_dict(device_types_item_data)

            device_types.append(device_types_item)

        quantity = cls(
            id=id,
            label=label,
            unit=unit,
            senml=senml,
            kind=kind,
            description=description,
            units=units,
            unit_optional=unit_optional,
            devices=devices,
            device_types=device_types,
        )

        quantity.additional_properties = d
        return quantity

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
