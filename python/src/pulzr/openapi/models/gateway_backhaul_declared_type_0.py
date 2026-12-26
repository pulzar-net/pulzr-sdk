from typing import Literal

GatewayBackhaulDeclaredType0 = Literal["cellular", "ethernet", "mesh", "wifi"]

GATEWAY_BACKHAUL_DECLARED_TYPE_0_VALUES: set[GatewayBackhaulDeclaredType0] = {
    "cellular",
    "ethernet",
    "mesh",
    "wifi",
}


def check_gateway_backhaul_declared_type_0(value: str) -> GatewayBackhaulDeclaredType0:
    if value in GATEWAY_BACKHAUL_DECLARED_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_BACKHAUL_DECLARED_TYPE_0_VALUES!r}"
    )
