from typing import Literal

GetGatewayLogLevel = Literal[
    "alert", "crit", "debug", "emerg", "err", "info", "notice", "warning"
]

GET_GATEWAY_LOG_LEVEL_VALUES: set[GetGatewayLogLevel] = {
    "alert",
    "crit",
    "debug",
    "emerg",
    "err",
    "info",
    "notice",
    "warning",
}


def check_get_gateway_log_level(value: str) -> GetGatewayLogLevel:
    if value in GET_GATEWAY_LOG_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_LOG_LEVEL_VALUES!r}"
    )
