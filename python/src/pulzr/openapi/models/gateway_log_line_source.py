from typing import Literal

GatewayLogLineSource = Literal[
    "command", "config", "connection", "firmware", "syslog", "system", "tunnel"
]

GATEWAY_LOG_LINE_SOURCE_VALUES: set[GatewayLogLineSource] = {
    "command",
    "config",
    "connection",
    "firmware",
    "syslog",
    "system",
    "tunnel",
}


def check_gateway_log_line_source(value: str) -> GatewayLogLineSource:
    if value in GATEWAY_LOG_LINE_SOURCE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_LOG_LINE_SOURCE_VALUES!r}"
    )
