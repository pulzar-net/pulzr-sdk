from typing import Literal

AdapterDeviceProtocol = Literal["ext", "modbus", "zigbee"]

ADAPTER_DEVICE_PROTOCOL_VALUES: set[AdapterDeviceProtocol] = {
    "ext",
    "modbus",
    "zigbee",
}


def check_adapter_device_protocol(value: str) -> AdapterDeviceProtocol:
    if value in ADAPTER_DEVICE_PROTOCOL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADAPTER_DEVICE_PROTOCOL_VALUES!r}"
    )
