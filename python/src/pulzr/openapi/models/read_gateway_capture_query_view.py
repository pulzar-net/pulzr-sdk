from typing import Literal

ReadGatewayCaptureQueryView = Literal["packets", "summary"]

READ_GATEWAY_CAPTURE_QUERY_VIEW_VALUES: set[ReadGatewayCaptureQueryView] = {
    "packets",
    "summary",
}


def check_read_gateway_capture_query_view(value: str) -> ReadGatewayCaptureQueryView:
    if value in READ_GATEWAY_CAPTURE_QUERY_VIEW_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {READ_GATEWAY_CAPTURE_QUERY_VIEW_VALUES!r}"
    )
