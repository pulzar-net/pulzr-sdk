from typing import Literal

PreviewSimulationBehavioursRequestFieldType = Literal["boolean", "number"]

PREVIEW_SIMULATION_BEHAVIOURS_REQUEST_FIELD_TYPE_VALUES: set[
    PreviewSimulationBehavioursRequestFieldType
] = {
    "boolean",
    "number",
}


def check_preview_simulation_behaviours_request_field_type(
    value: str,
) -> PreviewSimulationBehavioursRequestFieldType:
    if value in PREVIEW_SIMULATION_BEHAVIOURS_REQUEST_FIELD_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PREVIEW_SIMULATION_BEHAVIOURS_REQUEST_FIELD_TYPE_VALUES!r}"
    )
