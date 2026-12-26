from typing import Literal

GetCoverageQueryResolution = Literal[6, 7, 8, 9]

GET_COVERAGE_QUERY_RESOLUTION_VALUES: set[GetCoverageQueryResolution] = {
    6,
    7,
    8,
    9,
}


def check_get_coverage_query_resolution(value: int) -> GetCoverageQueryResolution:
    if value in GET_COVERAGE_QUERY_RESOLUTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_COVERAGE_QUERY_RESOLUTION_VALUES!r}"
    )
