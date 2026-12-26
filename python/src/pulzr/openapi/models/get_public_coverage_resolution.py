from typing import Literal

GetPublicCoverageResolution = Literal[6, 7, 8]

GET_PUBLIC_COVERAGE_RESOLUTION_VALUES: set[GetPublicCoverageResolution] = {
    6,
    7,
    8,
}


def check_get_public_coverage_resolution(value: int) -> GetPublicCoverageResolution:
    if value in GET_PUBLIC_COVERAGE_RESOLUTION_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_PUBLIC_COVERAGE_RESOLUTION_VALUES!r}"
    )
