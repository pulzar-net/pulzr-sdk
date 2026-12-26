from typing import Literal

PricingEstimateRequestSiteSensorEnvironment = Literal["indoor", "outdoor"]

PRICING_ESTIMATE_REQUEST_SITE_SENSOR_ENVIRONMENT_VALUES: set[
    PricingEstimateRequestSiteSensorEnvironment
] = {
    "indoor",
    "outdoor",
}


def check_pricing_estimate_request_site_sensor_environment(
    value: str,
) -> PricingEstimateRequestSiteSensorEnvironment:
    if value in PRICING_ESTIMATE_REQUEST_SITE_SENSOR_ENVIRONMENT_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PRICING_ESTIMATE_REQUEST_SITE_SENSOR_ENVIRONMENT_VALUES!r}"
    )
