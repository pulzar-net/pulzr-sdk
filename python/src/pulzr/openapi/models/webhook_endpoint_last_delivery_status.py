from typing import Literal

WebhookEndpointLastDeliveryStatus = Literal[
    "abandoned", "failed", "pending", "succeeded"
]

WEBHOOK_ENDPOINT_LAST_DELIVERY_STATUS_VALUES: set[WebhookEndpointLastDeliveryStatus] = {
    "abandoned",
    "failed",
    "pending",
    "succeeded",
}


def check_webhook_endpoint_last_delivery_status(
    value: str,
) -> WebhookEndpointLastDeliveryStatus:
    if value in WEBHOOK_ENDPOINT_LAST_DELIVERY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WEBHOOK_ENDPOINT_LAST_DELIVERY_STATUS_VALUES!r}"
    )
