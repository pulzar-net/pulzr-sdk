from typing import Literal

ListGatewayLogsLevel = Literal[
    "alert", "crit", "debug", "emerg", "err", "info", "notice", "warning"
]

LIST_GATEWAY_LOGS_LEVEL_VALUES: set[ListGatewayLogsLevel] = {
    "alert",
    "crit",
    "debug",
    "emerg",
    "err",
    "info",
    "notice",
    "warning",
}


def check_list_gateway_logs_level(value: str) -> ListGatewayLogsLevel:
    if value in LIST_GATEWAY_LOGS_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_GATEWAY_LOGS_LEVEL_VALUES!r}"
    )
