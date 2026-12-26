from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_config_write_config import DeviceConfigWriteConfig


T = TypeVar("T", bound="DeviceConfigWrite")


@_attrs_define
class DeviceConfigWrite:
    """
    Attributes:
        config (DeviceConfigWriteConfig):
        version (int | Unset): The version you loaded; 409 if it is no longer current.
    """

    config: DeviceConfigWriteConfig
    version: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "config": config,
            }
        )
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.device_config_write_config import DeviceConfigWriteConfig  # noqa: PLC0415

        d = dict(src_dict)
        config = DeviceConfigWriteConfig.from_dict(d.pop("config"))

        version = d.pop("version", UNSET)

        device_config_write = cls(
            config=config,
            version=version,
        )

        device_config_write.additional_properties = d
        return device_config_write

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
