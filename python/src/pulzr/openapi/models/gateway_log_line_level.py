from typing import Literal

GatewayLogLineLevel = Literal[
    "alert", "crit", "debug", "emerg", "err", "info", "notice", "warning"
]

GATEWAY_LOG_LINE_LEVEL_VALUES: set[GatewayLogLineLevel] = {
    "alert",
    "crit",
    "debug",
    "emerg",
    "err",
    "info",
    "notice",
    "warning",
}


def check_gateway_log_line_level(value: str) -> GatewayLogLineLevel:
    if value in GATEWAY_LOG_LINE_LEVEL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_LOG_LINE_LEVEL_VALUES!r}"
    )
