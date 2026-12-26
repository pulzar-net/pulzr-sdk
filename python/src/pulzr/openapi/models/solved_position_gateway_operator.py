from typing import Literal

SolvedPositionGatewayOperator = Literal["org", "parkeze"]

SOLVED_POSITION_GATEWAY_OPERATOR_VALUES: set[SolvedPositionGatewayOperator] = {
    "org",
    "parkeze",
}


def check_solved_position_gateway_operator(value: str) -> SolvedPositionGatewayOperator:
    if value in SOLVED_POSITION_GATEWAY_OPERATOR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SOLVED_POSITION_GATEWAY_OPERATOR_VALUES!r}"
    )
