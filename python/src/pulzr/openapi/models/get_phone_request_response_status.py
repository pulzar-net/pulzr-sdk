from typing import Literal

GetPhoneRequestResponseStatus = Literal["answered", "cancelled", "expired", "pending"]

GET_PHONE_REQUEST_RESPONSE_STATUS_VALUES: set[GetPhoneRequestResponseStatus] = {
    "answered",
    "cancelled",
    "expired",
    "pending",
}


def check_get_phone_request_response_status(
    value: str,
) -> GetPhoneRequestResponseStatus:
    if value in GET_PHONE_REQUEST_RESPONSE_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_PHONE_REQUEST_RESPONSE_STATUS_VALUES!r}"
    )
