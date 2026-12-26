from typing import Literal

GatewayNetworkKind = Literal["cellular", "wireguard"]

GATEWAY_NETWORK_KIND_VALUES: set[GatewayNetworkKind] = {
    "cellular",
    "wireguard",
}


def check_gateway_network_kind(value: str) -> GatewayNetworkKind:
    if value in GATEWAY_NETWORK_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_NETWORK_KIND_VALUES!r}"
    )
