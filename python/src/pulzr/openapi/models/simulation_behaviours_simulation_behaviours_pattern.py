from typing import Literal

SimulationBehavioursSimulationBehavioursPattern = Literal["flat", "sun", "work"]

SIMULATION_BEHAVIOURS_SIMULATION_BEHAVIOURS_PATTERN_VALUES: set[
    SimulationBehavioursSimulationBehavioursPattern
] = {
    "flat",
    "sun",
    "work",
}


def check_simulation_behaviours_simulation_behaviours_pattern(
    value: str,
) -> SimulationBehavioursSimulationBehavioursPattern:
    if value in SIMULATION_BEHAVIOURS_SIMULATION_BEHAVIOURS_PATTERN_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SIMULATION_BEHAVIOURS_SIMULATION_BEHAVIOURS_PATTERN_VALUES!r}"
    )
