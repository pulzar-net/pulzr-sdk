from typing import Literal

GatewayUplinkChangedDataFromType0 = Literal["cellular", "wifi", "wired"]

GATEWAY_UPLINK_CHANGED_DATA_FROM_TYPE_0_VALUES: set[
    GatewayUplinkChangedDataFromType0
] = {
    "cellular",
    "wifi",
    "wired",
}


def check_gateway_uplink_changed_data_from_type_0(
    value: str,
) -> GatewayUplinkChangedDataFromType0:
    if value in GATEWAY_UPLINK_CHANGED_DATA_FROM_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_UPLINK_CHANGED_DATA_FROM_TYPE_0_VALUES!r}"
    )
