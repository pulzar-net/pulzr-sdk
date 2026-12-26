from typing import Literal

GetGatewayRadiosResponseResultItemState = Literal[
    "failed", "free", "in-use", "missing", "unidentified", "unsupported"
]

GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_STATE_VALUES: set[
    GetGatewayRadiosResponseResultItemState
] = {
    "failed",
    "free",
    "in-use",
    "missing",
    "unidentified",
    "unsupported",
}


def check_get_gateway_radios_response_result_item_state(
    value: str,
) -> GetGatewayRadiosResponseResultItemState:
    if value in GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_STATE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_STATE_VALUES!r}"
    )
