from typing import Literal

GatewayTransferDirection = Literal["incoming", "outgoing"]

GATEWAY_TRANSFER_DIRECTION_VALUES: set[GatewayTransferDirection] = {
    "incoming",
    "outgoing",
}


def check_gateway_transfer_direction(value: str) -> GatewayTransferDirection:
    if value in GATEWAY_TRANSFER_DIRECTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_TRANSFER_DIRECTION_VALUES!r}"
    )
