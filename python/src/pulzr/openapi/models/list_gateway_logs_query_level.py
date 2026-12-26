from typing import Literal

ListGatewayLogsQueryLevel = Literal[
    "alert", "crit", "debug", "emerg", "err", "info", "notice", "warning"
]

LIST_GATEWAY_LOGS_QUERY_LEVEL_VALUES: set[ListGatewayLogsQueryLevel] = {
    "alert",
    "crit",
    "debug",
    "emerg",
    "err",
    "info",
    "notice",
    "warning",
}


def check_list_gateway_logs_query_level(value: str) -> ListGatewayLogsQueryLevel:
    if value in LIST_GATEWAY_LOGS_QUERY_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_GATEWAY_LOGS_QUERY_LEVEL_VALUES!r}"
    )
