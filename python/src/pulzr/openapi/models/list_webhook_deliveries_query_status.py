from typing import Literal

ListWebhookDeliveriesQueryStatus = Literal[
    "abandoned", "failed", "pending", "succeeded"
]

LIST_WEBHOOK_DELIVERIES_QUERY_STATUS_VALUES: set[ListWebhookDeliveriesQueryStatus] = {
    "abandoned",
    "failed",
    "pending",
    "succeeded",
}


def check_list_webhook_deliveries_query_status(
    value: str,
) -> ListWebhookDeliveriesQueryStatus:
    if value in LIST_WEBHOOK_DELIVERIES_QUERY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_WEBHOOK_DELIVERIES_QUERY_STATUS_VALUES!r}"
    )
