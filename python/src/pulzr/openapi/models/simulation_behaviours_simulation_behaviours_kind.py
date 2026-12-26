from typing import Literal

SimulationBehavioursSimulationBehavioursKind = Literal[
    "constant", "counter", "daily", "drain", "occupancy", "toggle", "walk"
]

SIMULATION_BEHAVIOURS_SIMULATION_BEHAVIOURS_KIND_VALUES: set[
    SimulationBehavioursSimulationBehavioursKind
] = {
    "constant",
    "counter",
    "daily",
    "drain",
    "occupancy",
    "toggle",
    "walk",
}


def check_simulation_behaviours_simulation_behaviours_kind(
    value: str,
) -> SimulationBehavioursSimulationBehavioursKind:
    if value in SIMULATION_BEHAVIOURS_SIMULATION_BEHAVIOURS_KIND_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SIMULATION_BEHAVIOURS_SIMULATION_BEHAVIOURS_KIND_VALUES!r}"
    )
