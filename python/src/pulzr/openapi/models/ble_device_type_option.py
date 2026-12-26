from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ble_device_type_option_occupancy import BleDeviceTypeOptionOccupancy


T = TypeVar("T", bound="BleDeviceTypeOption")


@_attrs_define
class BleDeviceTypeOption:
    """
    Attributes:
        id (UUID):
        name (str): "Vendor Model".
        description (str):
        occupancy (BleDeviceTypeOptionOccupancy | None):
        decoding (bool):
    """

    id: UUID
    name: str
    description: str
    occupancy: BleDeviceTypeOptionOccupancy | None
    decoding: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ble_device_type_option_occupancy import (
            BleDeviceTypeOptionOccupancy,  # noqa: PLC0415
        )

        id = str(self.id)

        name = self.name

        description = self.description

        occupancy: dict[str, Any] | None
        if isinstance(self.occupancy, BleDeviceTypeOptionOccupancy):
            occupancy = self.occupancy.to_dict()
        else:
            occupancy = self.occupancy

        decoding = self.decoding

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "occupancy": occupancy,
                "decoding": decoding,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ble_device_type_option_occupancy import (
            BleDeviceTypeOptionOccupancy,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        description = d.pop("description")

        def _parse_occupancy(data: object) -> BleDeviceTypeOptionOccupancy | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                occupancy_type_0 = BleDeviceTypeOptionOccupancy.from_dict(data)

                return occupancy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BleDeviceTypeOptionOccupancy | None, data)

        occupancy = _parse_occupancy(d.pop("occupancy"))

        decoding = d.pop("decoding")

        ble_device_type_option = cls(
            id=id,
            name=name,
            description=description,
            occupancy=occupancy,
            decoding=decoding,
        )

        ble_device_type_option.additional_properties = d
        return ble_device_type_option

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
