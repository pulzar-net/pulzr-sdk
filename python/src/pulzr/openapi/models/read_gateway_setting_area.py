from typing import Literal

ReadGatewaySettingArea = Literal[
    "bluetooth",
    "cellular",
    "dns",
    "gnss",
    "lan",
    "lorawan",
    "ports",
    "setup-ap",
    "speedtest",
    "uplinks",
    "wifi",
]

READ_GATEWAY_SETTING_AREA_VALUES: set[ReadGatewaySettingArea] = {
    "bluetooth",
    "cellular",
    "dns",
    "gnss",
    "lan",
    "lorawan",
    "ports",
    "setup-ap",
    "speedtest",
    "uplinks",
    "wifi",
}


def check_read_gateway_setting_area(value: str) -> ReadGatewaySettingArea:
    if value in READ_GATEWAY_SETTING_AREA_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {READ_GATEWAY_SETTING_AREA_VALUES!r}"
    )
