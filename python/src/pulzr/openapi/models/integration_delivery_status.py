from typing import Literal

IntegrationDeliveryStatus = Literal["abandoned", "failed", "pending", "succeeded"]

INTEGRATION_DELIVERY_STATUS_VALUES: set[IntegrationDeliveryStatus] = {
    "abandoned",
    "failed",
    "pending",
    "succeeded",
}


def check_integration_delivery_status(value: str) -> IntegrationDeliveryStatus:
    if value in INTEGRATION_DELIVERY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INTEGRATION_DELIVERY_STATUS_VALUES!r}"
    )
