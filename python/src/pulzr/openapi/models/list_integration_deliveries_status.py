from typing import Literal

ListIntegrationDeliveriesStatus = Literal["abandoned", "failed", "pending", "succeeded"]

LIST_INTEGRATION_DELIVERIES_STATUS_VALUES: set[ListIntegrationDeliveriesStatus] = {
    "abandoned",
    "failed",
    "pending",
    "succeeded",
}


def check_list_integration_deliveries_status(
    value: str,
) -> ListIntegrationDeliveriesStatus:
    if value in LIST_INTEGRATION_DELIVERIES_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INTEGRATION_DELIVERIES_STATUS_VALUES!r}"
    )
