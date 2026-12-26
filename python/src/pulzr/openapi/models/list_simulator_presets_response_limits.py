from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_simulator_presets_response_limits_expires_in_hours import (
        ListSimulatorPresetsResponseLimitsExpiresInHours,
    )
    from ..models.list_simulator_presets_response_limits_interval_seconds import (
        ListSimulatorPresetsResponseLimitsIntervalSeconds,
    )


T = TypeVar("T", bound="ListSimulatorPresetsResponseLimits")


@_attrs_define
class ListSimulatorPresetsResponseLimits:
    """
    Attributes:
        max_devices (int | Unset):
        devices (int | Unset):
        interval_seconds (ListSimulatorPresetsResponseLimitsIntervalSeconds | Unset):
        expires_in_hours (ListSimulatorPresetsResponseLimitsExpiresInHours | Unset):
    """

    max_devices: int | Unset = UNSET
    devices: int | Unset = UNSET
    interval_seconds: ListSimulatorPresetsResponseLimitsIntervalSeconds | Unset = UNSET
    expires_in_hours: ListSimulatorPresetsResponseLimitsExpiresInHours | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_devices = self.max_devices

        devices = self.devices

        interval_seconds: dict[str, Any] | Unset = UNSET
        if not isinstance(self.interval_seconds, Unset):
            interval_seconds = self.interval_seconds.to_dict()

        expires_in_hours: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expires_in_hours, Unset):
            expires_in_hours = self.expires_in_hours.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_devices is not UNSET:
            field_dict["maxDevices"] = max_devices
        if devices is not UNSET:
            field_dict["devices"] = devices
        if interval_seconds is not UNSET:
            field_dict["intervalSeconds"] = interval_seconds
        if expires_in_hours is not UNSET:
            field_dict["expiresInHours"] = expires_in_hours

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_simulator_presets_response_limits_expires_in_hours import (
            ListSimulatorPresetsResponseLimitsExpiresInHours,  # noqa: PLC0415
        )
        from ..models.list_simulator_presets_response_limits_interval_seconds import (
            ListSimulatorPresetsResponseLimitsIntervalSeconds,  # noqa: PLC0415
        )

        d = dict(src_dict)
        max_devices = d.pop("maxDevices", UNSET)

        devices = d.pop("devices", UNSET)

        _interval_seconds = d.pop("intervalSeconds", UNSET)
        interval_seconds: ListSimulatorPresetsResponseLimitsIntervalSeconds | Unset
        if isinstance(_interval_seconds, Unset):
            interval_seconds = UNSET
        else:
            interval_seconds = (
                ListSimulatorPresetsResponseLimitsIntervalSeconds.from_dict(
                    _interval_seconds
                )
            )

        _expires_in_hours = d.pop("expiresInHours", UNSET)
        expires_in_hours: ListSimulatorPresetsResponseLimitsExpiresInHours | Unset
        if isinstance(_expires_in_hours, Unset):
            expires_in_hours = UNSET
        else:
            expires_in_hours = (
                ListSimulatorPresetsResponseLimitsExpiresInHours.from_dict(
                    _expires_in_hours
                )
            )

        list_simulator_presets_response_limits = cls(
            max_devices=max_devices,
            devices=devices,
            interval_seconds=interval_seconds,
            expires_in_hours=expires_in_hours,
        )

        list_simulator_presets_response_limits.additional_properties = d
        return list_simulator_presets_response_limits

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
