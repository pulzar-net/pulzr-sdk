from typing import Literal

PricingEstimateRequestSiteSensorKind = Literal["ble", "lorawan"]

PRICING_ESTIMATE_REQUEST_SITE_SENSOR_KIND_VALUES: set[
    PricingEstimateRequestSiteSensorKind
] = {
    "ble",
    "lorawan",
}


def check_pricing_estimate_request_site_sensor_kind(
    value: str,
) -> PricingEstimateRequestSiteSensorKind:
    if value in PRICING_ESTIMATE_REQUEST_SITE_SENSOR_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PRICING_ESTIMATE_REQUEST_SITE_SENSOR_KIND_VALUES!r}"
    )
