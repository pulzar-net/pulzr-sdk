from typing import Literal

GatewayOnlineDataOutageCause = Literal["rebooted", "stayed_up", "unknown"]

GATEWAY_ONLINE_DATA_OUTAGE_CAUSE_VALUES: set[GatewayOnlineDataOutageCause] = {
    "rebooted",
    "stayed_up",
    "unknown",
}


def check_gateway_online_data_outage_cause(value: str) -> GatewayOnlineDataOutageCause:
    if value in GATEWAY_ONLINE_DATA_OUTAGE_CAUSE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_ONLINE_DATA_OUTAGE_CAUSE_VALUES!r}"
    )
