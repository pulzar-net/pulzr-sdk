from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pricing_estimate_request_site_sensor_environment import (
    PricingEstimateRequestSiteSensorEnvironment,
    check_pricing_estimate_request_site_sensor_environment,
)
from ..models.pricing_estimate_request_site_sensor_kind import (
    PricingEstimateRequestSiteSensorKind,
    check_pricing_estimate_request_site_sensor_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingEstimateRequestSiteSensor")


@_attrs_define
class PricingEstimateRequestSiteSensor:
    """
    Attributes:
        kind (PricingEstimateRequestSiteSensorKind):
        environment (PricingEstimateRequestSiteSensorEnvironment):
        count (int):
        area_sqm (float | Unset):
    """

    kind: PricingEstimateRequestSiteSensorKind
    environment: PricingEstimateRequestSiteSensorEnvironment
    count: int
    area_sqm: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        environment: str = self.environment

        count = self.count

        area_sqm = self.area_sqm

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "environment": environment,
                "count": count,
            }
        )
        if area_sqm is not UNSET:
            field_dict["areaSqm"] = area_sqm

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_pricing_estimate_request_site_sensor_kind(d.pop("kind"))

        environment = check_pricing_estimate_request_site_sensor_environment(
            d.pop("environment")
        )

        count = d.pop("count")

        area_sqm = d.pop("areaSqm", UNSET)

        pricing_estimate_request_site_sensor = cls(
            kind=kind,
            environment=environment,
            count=count,
            area_sqm=area_sqm,
        )

        pricing_estimate_request_site_sensor.additional_properties = d
        return pricing_estimate_request_site_sensor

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
