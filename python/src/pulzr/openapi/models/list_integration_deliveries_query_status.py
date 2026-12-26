from typing import Literal

ListIntegrationDeliveriesQueryStatus = Literal[
    "abandoned", "failed", "pending", "succeeded"
]

LIST_INTEGRATION_DELIVERIES_QUERY_STATUS_VALUES: set[
    ListIntegrationDeliveriesQueryStatus
] = {
    "abandoned",
    "failed",
    "pending",
    "succeeded",
}


def check_list_integration_deliveries_query_status(
    value: str,
) -> ListIntegrationDeliveriesQueryStatus:
    if value in LIST_INTEGRATION_DELIVERIES_QUERY_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INTEGRATION_DELIVERIES_QUERY_STATUS_VALUES!r}"
    )
