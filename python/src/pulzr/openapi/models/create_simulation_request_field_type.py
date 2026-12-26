from typing import Literal

CreateSimulationRequestFieldType = Literal["boolean", "number"]

CREATE_SIMULATION_REQUEST_FIELD_TYPE_VALUES: set[CreateSimulationRequestFieldType] = {
    "boolean",
    "number",
}


def check_create_simulation_request_field_type(
    value: str,
) -> CreateSimulationRequestFieldType:
    if value in CREATE_SIMULATION_REQUEST_FIELD_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_SIMULATION_REQUEST_FIELD_TYPE_VALUES!r}"
    )
