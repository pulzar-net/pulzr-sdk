from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GatewayBleSniffStorage")


@_attrs_define
class GatewayBleSniffStorage:
    """
    Attributes:
        kept_days (int | Unset):
        gateway_bytes (int | Unset):
        org_sniffed_bytes (int | Unset):
        org_storage_gb (float | None | Unset):
        cap_storage_gb (float | None | Unset):
        retention_days (int | None | Unset):
    """

    kept_days: int | Unset = UNSET
    gateway_bytes: int | Unset = UNSET
    org_sniffed_bytes: int | Unset = UNSET
    org_storage_gb: float | None | Unset = UNSET
    cap_storage_gb: float | None | Unset = UNSET
    retention_days: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kept_days = self.kept_days

        gateway_bytes = self.gateway_bytes

        org_sniffed_bytes = self.org_sniffed_bytes

        org_storage_gb: float | None | Unset
        if isinstance(self.org_storage_gb, Unset):
            org_storage_gb = UNSET
        else:
            org_storage_gb = self.org_storage_gb

        cap_storage_gb: float | None | Unset
        if isinstance(self.cap_storage_gb, Unset):
            cap_storage_gb = UNSET
        else:
            cap_storage_gb = self.cap_storage_gb

        retention_days: int | None | Unset
        if isinstance(self.retention_days, Unset):
            retention_days = UNSET
        else:
            retention_days = self.retention_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kept_days is not UNSET:
            field_dict["keptDays"] = kept_days
        if gateway_bytes is not UNSET:
            field_dict["gatewayBytes"] = gateway_bytes
        if org_sniffed_bytes is not UNSET:
            field_dict["orgSniffedBytes"] = org_sniffed_bytes
        if org_storage_gb is not UNSET:
            field_dict["orgStorageGb"] = org_storage_gb
        if cap_storage_gb is not UNSET:
            field_dict["capStorageGb"] = cap_storage_gb
        if retention_days is not UNSET:
            field_dict["retentionDays"] = retention_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kept_days = d.pop("keptDays", UNSET)

        gateway_bytes = d.pop("gatewayBytes", UNSET)

        org_sniffed_bytes = d.pop("orgSniffedBytes", UNSET)

        def _parse_org_storage_gb(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        org_storage_gb = _parse_org_storage_gb(d.pop("orgStorageGb", UNSET))

        def _parse_cap_storage_gb(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cap_storage_gb = _parse_cap_storage_gb(d.pop("capStorageGb", UNSET))

        def _parse_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retention_days = _parse_retention_days(d.pop("retentionDays", UNSET))

        gateway_ble_sniff_storage = cls(
            kept_days=kept_days,
            gateway_bytes=gateway_bytes,
            org_sniffed_bytes=org_sniffed_bytes,
            org_storage_gb=org_storage_gb,
            cap_storage_gb=cap_storage_gb,
            retention_days=retention_days,
        )

        gateway_ble_sniff_storage.additional_properties = d
        return gateway_ble_sniff_storage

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
