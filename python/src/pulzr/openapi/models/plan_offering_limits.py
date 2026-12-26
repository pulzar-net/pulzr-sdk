from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlanOfferingLimits")


@_attrs_define
class PlanOfferingLimits:
    """
    Attributes:
        devices (int | None | Unset):
        dashboards (int | None | Unset):
        applications (int | None | Unset):
        members (int | None | Unset):
        retention_days (int | None | Unset):
        can_claim_gateways (bool | Unset):
    """

    devices: int | None | Unset = UNSET
    dashboards: int | None | Unset = UNSET
    applications: int | None | Unset = UNSET
    members: int | None | Unset = UNSET
    retention_days: int | None | Unset = UNSET
    can_claim_gateways: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        devices: int | None | Unset
        if isinstance(self.devices, Unset):
            devices = UNSET
        else:
            devices = self.devices

        dashboards: int | None | Unset
        if isinstance(self.dashboards, Unset):
            dashboards = UNSET
        else:
            dashboards = self.dashboards

        applications: int | None | Unset
        if isinstance(self.applications, Unset):
            applications = UNSET
        else:
            applications = self.applications

        members: int | None | Unset
        if isinstance(self.members, Unset):
            members = UNSET
        else:
            members = self.members

        retention_days: int | None | Unset
        if isinstance(self.retention_days, Unset):
            retention_days = UNSET
        else:
            retention_days = self.retention_days

        can_claim_gateways = self.can_claim_gateways

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if devices is not UNSET:
            field_dict["devices"] = devices
        if dashboards is not UNSET:
            field_dict["dashboards"] = dashboards
        if applications is not UNSET:
            field_dict["applications"] = applications
        if members is not UNSET:
            field_dict["members"] = members
        if retention_days is not UNSET:
            field_dict["retentionDays"] = retention_days
        if can_claim_gateways is not UNSET:
            field_dict["canClaimGateways"] = can_claim_gateways

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_devices(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        devices = _parse_devices(d.pop("devices", UNSET))

        def _parse_dashboards(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        dashboards = _parse_dashboards(d.pop("dashboards", UNSET))

        def _parse_applications(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        applications = _parse_applications(d.pop("applications", UNSET))

        def _parse_members(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        members = _parse_members(d.pop("members", UNSET))

        def _parse_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retention_days = _parse_retention_days(d.pop("retentionDays", UNSET))

        can_claim_gateways = d.pop("canClaimGateways", UNSET)

        plan_offering_limits = cls(
            devices=devices,
            dashboards=dashboards,
            applications=applications,
            members=members,
            retention_days=retention_days,
            can_claim_gateways=can_claim_gateways,
        )

        plan_offering_limits.additional_properties = d
        return plan_offering_limits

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
