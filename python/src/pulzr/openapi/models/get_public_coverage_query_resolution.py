from typing import Literal

GetPublicCoverageQueryResolution = Literal[6, 7, 8]

GET_PUBLIC_COVERAGE_QUERY_RESOLUTION_VALUES: set[GetPublicCoverageQueryResolution] = {
    6,
    7,
    8,
}


def check_get_public_coverage_query_resolution(
    value: int,
) -> GetPublicCoverageQueryResolution:
    if value in GET_PUBLIC_COVERAGE_QUERY_RESOLUTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_PUBLIC_COVERAGE_QUERY_RESOLUTION_VALUES!r}"
    )
