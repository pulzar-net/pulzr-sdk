from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MeOrgQuotas")


@_attrs_define
class MeOrgQuotas:
    """The org's quota row as stored, snake_case, `{}` when none. Null limits are unlimited.

    Attributes:
        max_devices (int | None | Unset):
        max_dashboards (int | None | Unset):
        max_applications (int | None | Unset):
        max_members (int | None | Unset):
        retention_days (int | Unset):
        can_claim_gateways (bool | Unset):
        max_uplinks_month (int | None | Unset): A cap the parent set on this sub-org's uplinks this month.
        max_storage_gb (None | str | Unset): A cap the parent set on the telemetry this sub-org retains, in GB.
        max_sub_orgs (int | None | Unset):
    """

    max_devices: int | None | Unset = UNSET
    max_dashboards: int | None | Unset = UNSET
    max_applications: int | None | Unset = UNSET
    max_members: int | None | Unset = UNSET
    retention_days: int | Unset = UNSET
    can_claim_gateways: bool | Unset = UNSET
    max_uplinks_month: int | None | Unset = UNSET
    max_storage_gb: None | str | Unset = UNSET
    max_sub_orgs: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_devices: int | None | Unset
        if isinstance(self.max_devices, Unset):
            max_devices = UNSET
        else:
            max_devices = self.max_devices

        max_dashboards: int | None | Unset
        if isinstance(self.max_dashboards, Unset):
            max_dashboards = UNSET
        else:
            max_dashboards = self.max_dashboards

        max_applications: int | None | Unset
        if isinstance(self.max_applications, Unset):
            max_applications = UNSET
        else:
            max_applications = self.max_applications

        max_members: int | None | Unset
        if isinstance(self.max_members, Unset):
            max_members = UNSET
        else:
            max_members = self.max_members

        retention_days = self.retention_days

        can_claim_gateways = self.can_claim_gateways

        max_uplinks_month: int | None | Unset
        if isinstance(self.max_uplinks_month, Unset):
            max_uplinks_month = UNSET
        else:
            max_uplinks_month = self.max_uplinks_month

        max_storage_gb: None | str | Unset
        if isinstance(self.max_storage_gb, Unset):
            max_storage_gb = UNSET
        else:
            max_storage_gb = self.max_storage_gb

        max_sub_orgs: int | None | Unset
        if isinstance(self.max_sub_orgs, Unset):
            max_sub_orgs = UNSET
        else:
            max_sub_orgs = self.max_sub_orgs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_devices is not UNSET:
            field_dict["max_devices"] = max_devices
        if max_dashboards is not UNSET:
            field_dict["max_dashboards"] = max_dashboards
        if max_applications is not UNSET:
            field_dict["max_applications"] = max_applications
        if max_members is not UNSET:
            field_dict["max_members"] = max_members
        if retention_days is not UNSET:
            field_dict["retention_days"] = retention_days
        if can_claim_gateways is not UNSET:
            field_dict["can_claim_gateways"] = can_claim_gateways
        if max_uplinks_month is not UNSET:
            field_dict["max_uplinks_month"] = max_uplinks_month
        if max_storage_gb is not UNSET:
            field_dict["max_storage_gb"] = max_storage_gb
        if max_sub_orgs is not UNSET:
            field_dict["max_sub_orgs"] = max_sub_orgs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_max_devices(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_devices = _parse_max_devices(d.pop("max_devices", UNSET))

        def _parse_max_dashboards(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_dashboards = _parse_max_dashboards(d.pop("max_dashboards", UNSET))

        def _parse_max_applications(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_applications = _parse_max_applications(d.pop("max_applications", UNSET))

        def _parse_max_members(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_members = _parse_max_members(d.pop("max_members", UNSET))

        retention_days = d.pop("retention_days", UNSET)

        can_claim_gateways = d.pop("can_claim_gateways", UNSET)

        def _parse_max_uplinks_month(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_uplinks_month = _parse_max_uplinks_month(d.pop("max_uplinks_month", UNSET))

        def _parse_max_storage_gb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        max_storage_gb = _parse_max_storage_gb(d.pop("max_storage_gb", UNSET))

        def _parse_max_sub_orgs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_sub_orgs = _parse_max_sub_orgs(d.pop("max_sub_orgs", UNSET))

        me_org_quotas = cls(
            max_devices=max_devices,
            max_dashboards=max_dashboards,
            max_applications=max_applications,
            max_members=max_members,
            retention_days=retention_days,
            can_claim_gateways=can_claim_gateways,
            max_uplinks_month=max_uplinks_month,
            max_storage_gb=max_storage_gb,
            max_sub_orgs=max_sub_orgs,
        )

        me_org_quotas.additional_properties = d
        return me_org_quotas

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
