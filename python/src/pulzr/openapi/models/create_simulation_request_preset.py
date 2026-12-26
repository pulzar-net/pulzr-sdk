from typing import Literal

CreateSimulationRequestPreset = Literal["door", "environment", "parking", "water_level"]

CREATE_SIMULATION_REQUEST_PRESET_VALUES: set[CreateSimulationRequestPreset] = {
    "door",
    "environment",
    "parking",
    "water_level",
}


def check_create_simulation_request_preset(value: str) -> CreateSimulationRequestPreset:
    if value in CREATE_SIMULATION_REQUEST_PRESET_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_SIMULATION_REQUEST_PRESET_VALUES!r}"
    )
