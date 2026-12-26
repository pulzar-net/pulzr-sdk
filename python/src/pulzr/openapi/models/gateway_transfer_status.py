from typing import Literal

GatewayTransferStatus = Literal[
    "accepted", "accepting", "cancelled", "declined", "expired", "failed", "offered"
]

GATEWAY_TRANSFER_STATUS_VALUES: set[GatewayTransferStatus] = {
    "accepted",
    "accepting",
    "cancelled",
    "declined",
    "expired",
    "failed",
    "offered",
}


def check_gateway_transfer_status(value: str) -> GatewayTransferStatus:
    if value in GATEWAY_TRANSFER_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_TRANSFER_STATUS_VALUES!r}"
    )
