from typing import Literal

ReadGatewayCaptureView = Literal["packets", "summary"]

READ_GATEWAY_CAPTURE_VIEW_VALUES: set[ReadGatewayCaptureView] = {
    "packets",
    "summary",
}


def check_read_gateway_capture_view(value: str) -> ReadGatewayCaptureView:
    if value in READ_GATEWAY_CAPTURE_VIEW_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {READ_GATEWAY_CAPTURE_VIEW_VALUES!r}"
    )
