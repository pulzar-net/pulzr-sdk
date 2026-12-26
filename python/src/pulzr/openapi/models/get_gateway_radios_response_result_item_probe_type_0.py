from typing import Literal

GetGatewayRadiosResponseResultItemProbeType0 = Literal[
    "error", "no-answer", "not-allowed", "ok", "unavailable"
]

GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_PROBE_TYPE_0_VALUES: set[
    GetGatewayRadiosResponseResultItemProbeType0
] = {
    "error",
    "no-answer",
    "not-allowed",
    "ok",
    "unavailable",
}


def check_get_gateway_radios_response_result_item_probe_type_0(
    value: str,
) -> GetGatewayRadiosResponseResultItemProbeType0:
    if value in GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_PROBE_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_GATEWAY_RADIOS_RESPONSE_RESULT_ITEM_PROBE_TYPE_0_VALUES!r}"
    )
