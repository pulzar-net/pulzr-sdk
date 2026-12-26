from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.device_profile_option_occupancy import DeviceProfileOptionOccupancy


T = TypeVar("T", bound="DeviceProfileOption")


@_attrs_define
class DeviceProfileOption:
    """
    Attributes:
        id (UUID):
        name (str): The profile's stored name in the LNS. Resolves in `deviceProfile` on provisioning.
        device_type_name (None | str): "Vendor Model" of the type deployed to the profile, for a picker's label; null
            where none is.
        region (None | str):
        occupancy (DeviceProfileOptionOccupancy | None): Which decoded field means occupied, and optionally the value
            that counts.
    """

    id: UUID
    name: str
    device_type_name: None | str
    region: None | str
    occupancy: DeviceProfileOptionOccupancy | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_profile_option_occupancy import (
            DeviceProfileOptionOccupancy,  # noqa: PLC0415
        )

        id = str(self.id)

        name = self.name

        device_type_name: None | str
        device_type_name = self.device_type_name

        region: None | str
        region = self.region

        occupancy: dict[str, Any] | None
        if isinstance(self.occupancy, DeviceProfileOptionOccupancy):
            occupancy = self.occupancy.to_dict()
        else:
            occupancy = self.occupancy

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "deviceTypeName": device_type_name,
                "region": region,
                "occupancy": occupancy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_profile_option_occupancy import (
            DeviceProfileOptionOccupancy,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        def _parse_device_type_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        device_type_name = _parse_device_type_name(d.pop("deviceTypeName"))

        def _parse_region(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        region = _parse_region(d.pop("region"))

        def _parse_occupancy(data: object) -> DeviceProfileOptionOccupancy | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                occupancy_type_0 = DeviceProfileOptionOccupancy.from_dict(data)

                return occupancy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceProfileOptionOccupancy | None, data)

        occupancy = _parse_occupancy(d.pop("occupancy"))

        device_profile_option = cls(
            id=id,
            name=name,
            device_type_name=device_type_name,
            region=region,
            occupancy=occupancy,
        )

        device_profile_option.additional_properties = d
        return device_profile_option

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
