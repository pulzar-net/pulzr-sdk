from typing import Literal

LorawanSettingsMacVersion = Literal[
    "LORAWAN_1_0_0",
    "LORAWAN_1_0_1",
    "LORAWAN_1_0_2",
    "LORAWAN_1_0_3",
    "LORAWAN_1_0_4",
    "LORAWAN_1_1_0",
]

LORAWAN_SETTINGS_MAC_VERSION_VALUES: set[LorawanSettingsMacVersion] = {
    "LORAWAN_1_0_0",
    "LORAWAN_1_0_1",
    "LORAWAN_1_0_2",
    "LORAWAN_1_0_3",
    "LORAWAN_1_0_4",
    "LORAWAN_1_1_0",
}


def check_lorawan_settings_mac_version(value: str) -> LorawanSettingsMacVersion:
    if value in LORAWAN_SETTINGS_MAC_VERSION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LORAWAN_SETTINGS_MAC_VERSION_VALUES!r}"
    )
