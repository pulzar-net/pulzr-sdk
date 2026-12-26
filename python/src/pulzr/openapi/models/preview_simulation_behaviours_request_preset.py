from typing import Literal

PreviewSimulationBehavioursRequestPreset = Literal[
    "door", "environment", "parking", "water_level"
]

PREVIEW_SIMULATION_BEHAVIOURS_REQUEST_PRESET_VALUES: set[
    PreviewSimulationBehavioursRequestPreset
] = {
    "door",
    "environment",
    "parking",
    "water_level",
}


def check_preview_simulation_behaviours_request_preset(
    value: str,
) -> PreviewSimulationBehavioursRequestPreset:
    if value in PREVIEW_SIMULATION_BEHAVIOURS_REQUEST_PRESET_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PREVIEW_SIMULATION_BEHAVIOURS_REQUEST_PRESET_VALUES!r}"
    )
