from typing import Literal

GatewayBackhaulType0 = Literal["cellular", "ethernet", "mesh", "wifi"]

GATEWAY_BACKHAUL_TYPE_0_VALUES: set[GatewayBackhaulType0] = {
    "cellular",
    "ethernet",
    "mesh",
    "wifi",
}


def check_gateway_backhaul_type_0(value: str) -> GatewayBackhaulType0:
    if value in GATEWAY_BACKHAUL_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_BACKHAUL_TYPE_0_VALUES!r}"
    )
