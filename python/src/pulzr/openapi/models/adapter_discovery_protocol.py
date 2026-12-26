from typing import Literal

AdapterDiscoveryProtocol = Literal["ext", "modbus", "thread", "zigbee", "zwave"]

ADAPTER_DISCOVERY_PROTOCOL_VALUES: set[AdapterDiscoveryProtocol] = {
    "ext",
    "modbus",
    "thread",
    "zigbee",
    "zwave",
}


def check_adapter_discovery_protocol(value: str) -> AdapterDiscoveryProtocol:
    if value in ADAPTER_DISCOVERY_PROTOCOL_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADAPTER_DISCOVERY_PROTOCOL_VALUES!r}"
    )
