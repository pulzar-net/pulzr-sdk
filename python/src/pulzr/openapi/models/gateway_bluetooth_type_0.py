from typing import Literal

GatewayBluetoothType0 = Literal["off", "on"]

GATEWAY_BLUETOOTH_TYPE_0_VALUES: set[GatewayBluetoothType0] = {
    "off",
    "on",
}


def check_gateway_bluetooth_type_0(value: str) -> GatewayBluetoothType0:
    if value in GATEWAY_BLUETOOTH_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GATEWAY_BLUETOOTH_TYPE_0_VALUES!r}"
    )
