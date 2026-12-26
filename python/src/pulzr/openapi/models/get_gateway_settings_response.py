from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_gateway_settings_response_area import (
        GetGatewaySettingsResponseArea,
    )
    from ..models.get_gateway_settings_response_sim_quota_type_0 import (
        GetGatewaySettingsResponseSimQuotaType0,
    )


T = TypeVar("T", bound="GetGatewaySettingsResponse")


@_attrs_define
class GetGatewaySettingsResponse:
    """
    Attributes:
        os_version (None | str | Unset):
        path (None | str | Unset):
        metered (bool | None | Unset):
        sim_quota (GetGatewaySettingsResponseSimQuotaType0 | None | Unset):
        areas (list[GetGatewaySettingsResponseArea] | Unset):
    """

    os_version: None | str | Unset = UNSET
    path: None | str | Unset = UNSET
    metered: bool | None | Unset = UNSET
    sim_quota: GetGatewaySettingsResponseSimQuotaType0 | None | Unset = UNSET
    areas: list[GetGatewaySettingsResponseArea] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_gateway_settings_response_sim_quota_type_0 import (
            GetGatewaySettingsResponseSimQuotaType0,  # noqa: PLC0415
        )

        os_version: None | str | Unset
        if isinstance(self.os_version, Unset):
            os_version = UNSET
        else:
            os_version = self.os_version

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        metered: bool | None | Unset
        if isinstance(self.metered, Unset):
            metered = UNSET
        else:
            metered = self.metered

        sim_quota: dict[str, Any] | None | Unset
        if isinstance(self.sim_quota, Unset):
            sim_quota = UNSET
        elif isinstance(self.sim_quota, GetGatewaySettingsResponseSimQuotaType0):
            sim_quota = self.sim_quota.to_dict()
        else:
            sim_quota = self.sim_quota

        areas: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.areas, Unset):
            areas = []
            for areas_item_data in self.areas:
                areas_item = areas_item_data.to_dict()
                areas.append(areas_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if os_version is not UNSET:
            field_dict["osVersion"] = os_version
        if path is not UNSET:
            field_dict["path"] = path
        if metered is not UNSET:
            field_dict["metered"] = metered
        if sim_quota is not UNSET:
            field_dict["simQuota"] = sim_quota
        if areas is not UNSET:
            field_dict["areas"] = areas

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_gateway_settings_response_area import (
            GetGatewaySettingsResponseArea,  # noqa: PLC0415
        )
        from ..models.get_gateway_settings_response_sim_quota_type_0 import (
            GetGatewaySettingsResponseSimQuotaType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_os_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        os_version = _parse_os_version(d.pop("osVersion", UNSET))

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        def _parse_metered(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        metered = _parse_metered(d.pop("metered", UNSET))

        def _parse_sim_quota(
            data: object,
        ) -> GetGatewaySettingsResponseSimQuotaType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sim_quota_type_0 = GetGatewaySettingsResponseSimQuotaType0.from_dict(
                    data
                )

                return sim_quota_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetGatewaySettingsResponseSimQuotaType0 | None | Unset, data)

        sim_quota = _parse_sim_quota(d.pop("simQuota", UNSET))

        _areas = d.pop("areas", UNSET)
        areas: list[GetGatewaySettingsResponseArea] | Unset = UNSET
        if _areas is not UNSET:
            areas = []
            for areas_item_data in _areas:
                areas_item = GetGatewaySettingsResponseArea.from_dict(areas_item_data)

                areas.append(areas_item)

        get_gateway_settings_response = cls(
            os_version=os_version,
            path=path,
            metered=metered,
            sim_quota=sim_quota,
            areas=areas,
        )

        get_gateway_settings_response.additional_properties = d
        return get_gateway_settings_response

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
