from typing import Literal

CoverageGatewayOperator = Literal["org", "parkeze"]

COVERAGE_GATEWAY_OPERATOR_VALUES: set[CoverageGatewayOperator] = {
    "org",
    "parkeze",
}


def check_coverage_gateway_operator(value: str) -> CoverageGatewayOperator:
    if value in COVERAGE_GATEWAY_OPERATOR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {COVERAGE_GATEWAY_OPERATOR_VALUES!r}"
    )
