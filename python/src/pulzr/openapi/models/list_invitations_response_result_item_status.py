from typing import Literal

ListInvitationsResponseResultItemStatus = Literal["expired", "pending"]

LIST_INVITATIONS_RESPONSE_RESULT_ITEM_STATUS_VALUES: set[
    ListInvitationsResponseResultItemStatus
] = {
    "expired",
    "pending",
}


def check_list_invitations_response_result_item_status(
    value: str,
) -> ListInvitationsResponseResultItemStatus:
    if value in LIST_INVITATIONS_RESPONSE_RESULT_ITEM_STATUS_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INVITATIONS_RESPONSE_RESULT_ITEM_STATUS_VALUES!r}"
    )
