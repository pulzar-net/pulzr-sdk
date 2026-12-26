from typing import Literal

GetGatewayLogQueryLevel = Literal[
    "alert", "crit", "debug", "emerg", "err", "info", "notice", "warning"
]

GET_GATEWAY_LOG_QUERY_LEVEL_VALUES: set[GetGatewayLogQueryLevel] = {
    "alert",
    "crit",
    "debug",
    "emerg",
    "err",
    "info",
    "notice",
    "warning",
}


def check_get_gateway_log_query_level(value: str) -> GetGatewayLogQueryLevel:
    if value in GET_GATEWAY_LOG_QUERY_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_LOG_QUERY_LEVEL_VALUES!r}"
    )
