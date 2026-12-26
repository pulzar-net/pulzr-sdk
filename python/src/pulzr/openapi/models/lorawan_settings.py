from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.lorawan_settings_mac_version import (
    LorawanSettingsMacVersion,
    check_lorawan_settings_mac_version,
)
from ..models.lorawan_settings_reg_params_revision import (
    LorawanSettingsRegParamsRevision,
    check_lorawan_settings_reg_params_revision,
)
from ..models.lorawan_settings_region import (
    LorawanSettingsRegion,
    check_lorawan_settings_region,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="LorawanSettings")


@_attrs_define
class LorawanSettings:
    """Device profile settings. Unknown keys are dropped.

    Attributes:
        region (LorawanSettingsRegion | Unset):  Default: 'US915'.
        mac_version (LorawanSettingsMacVersion | Unset):  Default: 'LORAWAN_1_0_3'.
        reg_params_revision (LorawanSettingsRegParamsRevision | Unset):  Default: 'A'.
        supports_otaa (bool | Unset):  Default: True.
        supports_class_b (bool | Unset):  Default: False.
        supports_class_c (bool | Unset):  Default: False.
        uplink_interval_seconds (int | Unset):  Default: 3600.
    """

    region: LorawanSettingsRegion | Unset = "US915"
    mac_version: LorawanSettingsMacVersion | Unset = "LORAWAN_1_0_3"
    reg_params_revision: LorawanSettingsRegParamsRevision | Unset = "A"
    supports_otaa: bool | Unset = True
    supports_class_b: bool | Unset = False
    supports_class_c: bool | Unset = False
    uplink_interval_seconds: int | Unset = 3600
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        region: str | Unset = UNSET
        if not isinstance(self.region, Unset):
            region = self.region

        mac_version: str | Unset = UNSET
        if not isinstance(self.mac_version, Unset):
            mac_version = self.mac_version

        reg_params_revision: str | Unset = UNSET
        if not isinstance(self.reg_params_revision, Unset):
            reg_params_revision = self.reg_params_revision

        supports_otaa = self.supports_otaa

        supports_class_b = self.supports_class_b

        supports_class_c = self.supports_class_c

        uplink_interval_seconds = self.uplink_interval_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if region is not UNSET:
            field_dict["region"] = region
        if mac_version is not UNSET:
            field_dict["macVersion"] = mac_version
        if reg_params_revision is not UNSET:
            field_dict["regParamsRevision"] = reg_params_revision
        if supports_otaa is not UNSET:
            field_dict["supportsOtaa"] = supports_otaa
        if supports_class_b is not UNSET:
            field_dict["supportsClassB"] = supports_class_b
        if supports_class_c is not UNSET:
            field_dict["supportsClassC"] = supports_class_c
        if uplink_interval_seconds is not UNSET:
            field_dict["uplinkIntervalSeconds"] = uplink_interval_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _region = d.pop("region", UNSET)
        region: LorawanSettingsRegion | Unset
        if isinstance(_region, Unset):
            region = UNSET
        else:
            region = check_lorawan_settings_region(_region)

        _mac_version = d.pop("macVersion", UNSET)
        mac_version: LorawanSettingsMacVersion | Unset
        if isinstance(_mac_version, Unset):
            mac_version = UNSET
        else:
            mac_version = check_lorawan_settings_mac_version(_mac_version)

        _reg_params_revision = d.pop("regParamsRevision", UNSET)
        reg_params_revision: LorawanSettingsRegParamsRevision | Unset
        if isinstance(_reg_params_revision, Unset):
            reg_params_revision = UNSET
        else:
            reg_params_revision = check_lorawan_settings_reg_params_revision(
                _reg_params_revision
            )

        supports_otaa = d.pop("supportsOtaa", UNSET)

        supports_class_b = d.pop("supportsClassB", UNSET)

        supports_class_c = d.pop("supportsClassC", UNSET)

        uplink_interval_seconds = d.pop("uplinkIntervalSeconds", UNSET)

        lorawan_settings = cls(
            region=region,
            mac_version=mac_version,
            reg_params_revision=reg_params_revision,
            supports_otaa=supports_otaa,
            supports_class_b=supports_class_b,
            supports_class_c=supports_class_c,
            uplink_interval_seconds=uplink_interval_seconds,
        )

        lorawan_settings.additional_properties = d
        return lorawan_settings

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
