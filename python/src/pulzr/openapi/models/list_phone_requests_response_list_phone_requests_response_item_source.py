from typing import Literal

ListPhoneRequestsResponseListPhoneRequestsResponseItemSource = Literal[
    "codec", "console", "signin", "stepup"
]

LIST_PHONE_REQUESTS_RESPONSE_LIST_PHONE_REQUESTS_RESPONSE_ITEM_SOURCE_VALUES: set[
    ListPhoneRequestsResponseListPhoneRequestsResponseItemSource
] = {
    "codec",
    "console",
    "signin",
    "stepup",
}


def check_list_phone_requests_response_list_phone_requests_response_item_source(
    value: str,
) -> ListPhoneRequestsResponseListPhoneRequestsResponseItemSource:
    if (
        value
        in LIST_PHONE_REQUESTS_RESPONSE_LIST_PHONE_REQUESTS_RESPONSE_ITEM_SOURCE_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PHONE_REQUESTS_RESPONSE_LIST_PHONE_REQUESTS_RESPONSE_ITEM_SOURCE_VALUES!r}"
    )
