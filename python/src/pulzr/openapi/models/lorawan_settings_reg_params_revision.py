from typing import Literal

LorawanSettingsRegParamsRevision = Literal[
    "A", "B", "RP002_1_0_0", "RP002_1_0_1", "RP002_1_0_2", "RP002_1_0_3"
]

LORAWAN_SETTINGS_REG_PARAMS_REVISION_VALUES: set[LorawanSettingsRegParamsRevision] = {
    "A",
    "B",
    "RP002_1_0_0",
    "RP002_1_0_1",
    "RP002_1_0_2",
    "RP002_1_0_3",
}


def check_lorawan_settings_reg_params_revision(
    value: str,
) -> LorawanSettingsRegParamsRevision:
    if value in LORAWAN_SETTINGS_REG_PARAMS_REVISION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LORAWAN_SETTINGS_REG_PARAMS_REVISION_VALUES!r}"
    )
