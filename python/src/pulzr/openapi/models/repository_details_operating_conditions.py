from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_range import RepositoryRange


T = TypeVar("T", bound="RepositoryDetailsOperatingConditions")


@_attrs_define
class RepositoryDetailsOperatingConditions:
    """Temperature in degrees Celsius, relative humidity in percent.

    Attributes:
        temperature (RepositoryRange | Unset):
        relative_humidity (RepositoryRange | Unset):
    """

    temperature: RepositoryRange | Unset = UNSET
    relative_humidity: RepositoryRange | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        temperature: dict[str, Any] | Unset = UNSET
        if not isinstance(self.temperature, Unset):
            temperature = self.temperature.to_dict()

        relative_humidity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.relative_humidity, Unset):
            relative_humidity = self.relative_humidity.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if temperature is not UNSET:
            field_dict["temperature"] = temperature
        if relative_humidity is not UNSET:
            field_dict["relativeHumidity"] = relative_humidity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_range import RepositoryRange  # noqa: PLC0415

        d = dict(src_dict)
        _temperature = d.pop("temperature", UNSET)
        temperature: RepositoryRange | Unset
        if isinstance(_temperature, Unset):
            temperature = UNSET
        else:
            temperature = RepositoryRange.from_dict(_temperature)

        _relative_humidity = d.pop("relativeHumidity", UNSET)
        relative_humidity: RepositoryRange | Unset
        if isinstance(_relative_humidity, Unset):
            relative_humidity = UNSET
        else:
            relative_humidity = RepositoryRange.from_dict(_relative_humidity)

        repository_details_operating_conditions = cls(
            temperature=temperature,
            relative_humidity=relative_humidity,
        )

        repository_details_operating_conditions.additional_properties = d
        return repository_details_operating_conditions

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
