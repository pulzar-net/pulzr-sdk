from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.occupancy_rule import OccupancyRule


T = TypeVar("T", bound="DeviceDeviceType")


@_attrs_define
class DeviceDeviceType:
    """
    Attributes:
        id (UUID | Unset):
        vendor (str | Unset):
        model (str | Unset):
        occupancy (None | OccupancyRule | Unset): Which field means occupied, for a parking sensor; null for any other
            type.
    """

    id: UUID | Unset = UNSET
    vendor: str | Unset = UNSET
    model: str | Unset = UNSET
    occupancy: None | OccupancyRule | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.occupancy_rule import OccupancyRule  # noqa: PLC0415

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        vendor = self.vendor

        model = self.model

        occupancy: dict[str, Any] | None | Unset
        if isinstance(self.occupancy, Unset):
            occupancy = UNSET
        elif isinstance(self.occupancy, OccupancyRule):
            occupancy = self.occupancy.to_dict()
        else:
            occupancy = self.occupancy

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if occupancy is not UNSET:
            field_dict["occupancy"] = occupancy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.occupancy_rule import OccupancyRule  # noqa: PLC0415

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        vendor = d.pop("vendor", UNSET)

        model = d.pop("model", UNSET)

        def _parse_occupancy(data: object) -> None | OccupancyRule | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                occupancy_type_0 = OccupancyRule.from_dict(data)

                return occupancy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OccupancyRule | Unset, data)

        occupancy = _parse_occupancy(d.pop("occupancy", UNSET))

        device_device_type = cls(
            id=id,
            vendor=vendor,
            model=model,
            occupancy=occupancy,
        )

        device_device_type.additional_properties = d
        return device_device_type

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
