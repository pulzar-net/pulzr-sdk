from typing import Literal

DeviceIsolatedDataRadioProtocolType0 = Literal["ble", "zigbee", "zwave"]

DEVICE_ISOLATED_DATA_RADIO_PROTOCOL_TYPE_0_VALUES: set[
    DeviceIsolatedDataRadioProtocolType0
] = {
    "ble",
    "zigbee",
    "zwave",
}


def check_device_isolated_data_radio_protocol_type_0(
    value: str,
) -> DeviceIsolatedDataRadioProtocolType0:
    if value in DEVICE_ISOLATED_DATA_RADIO_PROTOCOL_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_ISOLATED_DATA_RADIO_PROTOCOL_TYPE_0_VALUES!r}"
    )
