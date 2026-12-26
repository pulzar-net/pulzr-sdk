from typing import Literal

GatewayNetworkOwner = Literal["organization", "parkeze"]

GATEWAY_NETWORK_OWNER_VALUES: set[GatewayNetworkOwner] = {
    "organization",
    "parkeze",
}


def check_gateway_network_owner(value: str) -> GatewayNetworkOwner:
    if value in GATEWAY_NETWORK_OWNER_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_NETWORK_OWNER_VALUES!r}"
    )
