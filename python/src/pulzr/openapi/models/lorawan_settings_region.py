from typing import Literal

LorawanSettingsRegion = Literal[
    "AS923",
    "AS923_2",
    "AS923_3",
    "AS923_4",
    "AU915",
    "CN470",
    "CN779",
    "EU433",
    "EU868",
    "IN865",
    "ISM2400",
    "KR920",
    "RU864",
    "US915",
]

LORAWAN_SETTINGS_REGION_VALUES: set[LorawanSettingsRegion] = {
    "AS923",
    "AS923_2",
    "AS923_3",
    "AS923_4",
    "AU915",
    "CN470",
    "CN779",
    "EU433",
    "EU868",
    "IN865",
    "ISM2400",
    "KR920",
    "RU864",
    "US915",
}


def check_lorawan_settings_region(value: str) -> LorawanSettingsRegion:
    if value in LORAWAN_SETTINGS_REGION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LORAWAN_SETTINGS_REGION_VALUES!r}"
    )
