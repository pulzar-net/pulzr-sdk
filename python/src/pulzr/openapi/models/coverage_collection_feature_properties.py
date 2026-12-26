from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.coverage_collection_feature_properties_grade import (
    CoverageCollectionFeaturePropertiesGrade,
    check_coverage_collection_feature_properties_grade,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CoverageCollectionFeatureProperties")


@_attrs_define
class CoverageCollectionFeatureProperties:
    """
    Attributes:
        cell (str | Unset):
        rssi (float | Unset): Mean RSSI of the cell's best gateway, dBm.
        rssi_max (int | Unset):
        snr (float | None | Unset):
        samples (int | Unset):
        grade (CoverageCollectionFeaturePropertiesGrade | Unset):
        gateways (int | Unset):
        gateway_id (str | Unset): Not in the public layer.
        last_at (datetime.datetime | Unset): Not in the public layer, which gives `lastMonth`.
        last_month (str | Unset):
    """

    cell: str | Unset = UNSET
    rssi: float | Unset = UNSET
    rssi_max: int | Unset = UNSET
    snr: float | None | Unset = UNSET
    samples: int | Unset = UNSET
    grade: CoverageCollectionFeaturePropertiesGrade | Unset = UNSET
    gateways: int | Unset = UNSET
    gateway_id: str | Unset = UNSET
    last_at: datetime.datetime | Unset = UNSET
    last_month: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cell = self.cell

        rssi = self.rssi

        rssi_max = self.rssi_max

        snr: float | None | Unset
        if isinstance(self.snr, Unset):
            snr = UNSET
        else:
            snr = self.snr

        samples = self.samples

        grade: str | Unset = UNSET
        if not isinstance(self.grade, Unset):
            grade = self.grade

        gateways = self.gateways

        gateway_id = self.gateway_id

        last_at: str | Unset = UNSET
        if not isinstance(self.last_at, Unset):
            last_at = self.last_at.isoformat()

        last_month = self.last_month

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cell is not UNSET:
            field_dict["cell"] = cell
        if rssi is not UNSET:
            field_dict["rssi"] = rssi
        if rssi_max is not UNSET:
            field_dict["rssiMax"] = rssi_max
        if snr is not UNSET:
            field_dict["snr"] = snr
        if samples is not UNSET:
            field_dict["samples"] = samples
        if grade is not UNSET:
            field_dict["grade"] = grade
        if gateways is not UNSET:
            field_dict["gateways"] = gateways
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id
        if last_at is not UNSET:
            field_dict["lastAt"] = last_at
        if last_month is not UNSET:
            field_dict["lastMonth"] = last_month

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cell = d.pop("cell", UNSET)

        rssi = d.pop("rssi", UNSET)

        rssi_max = d.pop("rssiMax", UNSET)

        def _parse_snr(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        snr = _parse_snr(d.pop("snr", UNSET))

        samples = d.pop("samples", UNSET)

        _grade = d.pop("grade", UNSET)
        grade: CoverageCollectionFeaturePropertiesGrade | Unset
        if isinstance(_grade, Unset):
            grade = UNSET
        else:
            grade = check_coverage_collection_feature_properties_grade(_grade)

        gateways = d.pop("gateways", UNSET)

        gateway_id = d.pop("gatewayId", UNSET)

        _last_at = d.pop("lastAt", UNSET)
        last_at: datetime.datetime | Unset
        if isinstance(_last_at, Unset):
            last_at = UNSET
        else:
            last_at = datetime.datetime.fromisoformat(_last_at)

        last_month = d.pop("lastMonth", UNSET)

        coverage_collection_feature_properties = cls(
            cell=cell,
            rssi=rssi,
            rssi_max=rssi_max,
            snr=snr,
            samples=samples,
            grade=grade,
            gateways=gateways,
            gateway_id=gateway_id,
            last_at=last_at,
            last_month=last_month,
        )

        coverage_collection_feature_properties.additional_properties = d
        return coverage_collection_feature_properties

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
