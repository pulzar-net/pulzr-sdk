from typing import Literal

PricingEstimateRequestSiteBackhaul = Literal["cellular", "wired"]

PRICING_ESTIMATE_REQUEST_SITE_BACKHAUL_VALUES: set[
    PricingEstimateRequestSiteBackhaul
] = {
    "cellular",
    "wired",
}


def check_pricing_estimate_request_site_backhaul(
    value: str,
) -> PricingEstimateRequestSiteBackhaul:
    if value in PRICING_ESTIMATE_REQUEST_SITE_BACKHAUL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PRICING_ESTIMATE_REQUEST_SITE_BACKHAUL_VALUES!r}"
    )
