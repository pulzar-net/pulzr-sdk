from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pricing_estimate_request_site_backhaul import (
    PricingEstimateRequestSiteBackhaul,
    check_pricing_estimate_request_site_backhaul,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_estimate_request_site_sensor import (
        PricingEstimateRequestSiteSensor,
    )


T = TypeVar("T", bound="PricingEstimateRequestSite")


@_attrs_define
class PricingEstimateRequestSite:
    """
    Attributes:
        backhaul (PricingEstimateRequestSiteBackhaul):
        sensors (list[PricingEstimateRequestSiteSensor]):
        name (str | Unset):
    """

    backhaul: PricingEstimateRequestSiteBackhaul
    sensors: list[PricingEstimateRequestSiteSensor]
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backhaul: str = self.backhaul

        sensors = []
        for sensors_item_data in self.sensors:
            sensors_item = sensors_item_data.to_dict()
            sensors.append(sensors_item)

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "backhaul": backhaul,
                "sensors": sensors,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_estimate_request_site_sensor import (
            PricingEstimateRequestSiteSensor,  # noqa: PLC0415
        )

        d = dict(src_dict)
        backhaul = check_pricing_estimate_request_site_backhaul(d.pop("backhaul"))

        sensors = []
        _sensors = d.pop("sensors")
        for sensors_item_data in _sensors:
            sensors_item = PricingEstimateRequestSiteSensor.from_dict(sensors_item_data)

            sensors.append(sensors_item)

        name = d.pop("name", UNSET)

        pricing_estimate_request_site = cls(
            backhaul=backhaul,
            sensors=sensors,
            name=name,
        )

        pricing_estimate_request_site.additional_properties = d
        return pricing_estimate_request_site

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
