from typing import Literal

GatewayUplinkChangedDataTo = Literal["cellular", "wifi", "wired"]

GATEWAY_UPLINK_CHANGED_DATA_TO_VALUES: set[GatewayUplinkChangedDataTo] = {
    "cellular",
    "wifi",
    "wired",
}


def check_gateway_uplink_changed_data_to(value: str) -> GatewayUplinkChangedDataTo:
    if value in GATEWAY_UPLINK_CHANGED_DATA_TO_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_UPLINK_CHANGED_DATA_TO_VALUES!r}"
    )
