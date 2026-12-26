from typing import Literal

GetCoverageResolution = Literal[6, 7, 8, 9]

GET_COVERAGE_RESOLUTION_VALUES: set[GetCoverageResolution] = {
    6,
    7,
    8,
    9,
}


def check_get_coverage_resolution(value: int) -> GetCoverageResolution:
    if value in GET_COVERAGE_RESOLUTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_COVERAGE_RESOLUTION_VALUES!r}"
    )
