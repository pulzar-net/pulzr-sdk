from typing import Literal

GatewayCanItem = Literal[
    "addons", "console", "lock", "manage", "read", "release", "shell", "transfer"
]

GATEWAY_CAN_ITEM_VALUES: set[GatewayCanItem] = {
    "addons",
    "console",
    "lock",
    "manage",
    "read",
    "release",
    "shell",
    "transfer",
}


def check_gateway_can_item(value: str) -> GatewayCanItem:
    if value in GATEWAY_CAN_ITEM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_CAN_ITEM_VALUES!r}"
    )
