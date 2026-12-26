from typing import Literal

ListPhoneRequestsResponseListPhoneRequestsResponseItemKind = Literal[
    "approve", "codec", "scan"
]

LIST_PHONE_REQUESTS_RESPONSE_LIST_PHONE_REQUESTS_RESPONSE_ITEM_KIND_VALUES: set[
    ListPhoneRequestsResponseListPhoneRequestsResponseItemKind
] = {
    "approve",
    "codec",
    "scan",
}


def check_list_phone_requests_response_list_phone_requests_response_item_kind(
    value: str,
) -> ListPhoneRequestsResponseListPhoneRequestsResponseItemKind:
    if (
        value
        in LIST_PHONE_REQUESTS_RESPONSE_LIST_PHONE_REQUESTS_RESPONSE_ITEM_KIND_VALUES
    ):
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PHONE_REQUESTS_RESPONSE_LIST_PHONE_REQUESTS_RESPONSE_ITEM_KIND_VALUES!r}"
    )
