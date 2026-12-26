from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pricing_estimate_monthly import PricingEstimateMonthly
    from ..models.pricing_estimate_one_time import PricingEstimateOneTime
    from ..models.pricing_estimate_plan import PricingEstimatePlan
    from ..models.pricing_estimate_sims import PricingEstimateSims
    from ..models.pricing_estimate_site import PricingEstimateSite
    from ..models.pricing_gateway_line import PricingGatewayLine


T = TypeVar("T", bound="PricingEstimate")


@_attrs_define
class PricingEstimate:
    """
    Attributes:
        devices (int):
        plan (PricingEstimatePlan): The self-serve plan that fits, as in the price list.
        sites (list[PricingEstimateSite]):
        gateways (list[PricingGatewayLine]):
        sims (PricingEstimateSims):
        one_time (PricingEstimateOneTime): Gateways with their setup fees, SIM fees, and the total.
        monthly (PricingEstimateMonthly):
    """

    devices: int
    plan: PricingEstimatePlan
    sites: list[PricingEstimateSite]
    gateways: list[PricingGatewayLine]
    sims: PricingEstimateSims
    one_time: PricingEstimateOneTime
    monthly: PricingEstimateMonthly
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        devices = self.devices

        plan = self.plan.to_dict()

        sites = []
        for sites_item_data in self.sites:
            sites_item = sites_item_data.to_dict()
            sites.append(sites_item)

        gateways = []
        for gateways_item_data in self.gateways:
            gateways_item = gateways_item_data.to_dict()
            gateways.append(gateways_item)

        sims = self.sims.to_dict()

        one_time = self.one_time.to_dict()

        monthly = self.monthly.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "devices": devices,
                "plan": plan,
                "sites": sites,
                "gateways": gateways,
                "sims": sims,
                "oneTime": one_time,
                "monthly": monthly,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_estimate_monthly import PricingEstimateMonthly  # noqa: PLC0415
        from ..models.pricing_estimate_one_time import PricingEstimateOneTime  # noqa: PLC0415
        from ..models.pricing_estimate_plan import PricingEstimatePlan  # noqa: PLC0415
        from ..models.pricing_estimate_sims import PricingEstimateSims  # noqa: PLC0415
        from ..models.pricing_estimate_site import PricingEstimateSite  # noqa: PLC0415
        from ..models.pricing_gateway_line import PricingGatewayLine  # noqa: PLC0415

        d = dict(src_dict)
        devices = d.pop("devices")

        plan = PricingEstimatePlan.from_dict(d.pop("plan"))

        sites = []
        _sites = d.pop("sites")
        for sites_item_data in _sites:
            sites_item = PricingEstimateSite.from_dict(sites_item_data)

            sites.append(sites_item)

        gateways = []
        _gateways = d.pop("gateways")
        for gateways_item_data in _gateways:
            gateways_item = PricingGatewayLine.from_dict(gateways_item_data)

            gateways.append(gateways_item)

        sims = PricingEstimateSims.from_dict(d.pop("sims"))

        one_time = PricingEstimateOneTime.from_dict(d.pop("oneTime"))

        monthly = PricingEstimateMonthly.from_dict(d.pop("monthly"))

        pricing_estimate = cls(
            devices=devices,
            plan=plan,
            sites=sites,
            gateways=gateways,
            sims=sims,
            one_time=one_time,
            monthly=monthly,
        )

        pricing_estimate.additional_properties = d
        return pricing_estimate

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
