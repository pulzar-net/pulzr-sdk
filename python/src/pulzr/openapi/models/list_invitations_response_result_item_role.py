from typing import Literal

ListInvitationsResponseResultItemRole = Literal["admin", "member"]

LIST_INVITATIONS_RESPONSE_RESULT_ITEM_ROLE_VALUES: set[
    ListInvitationsResponseResultItemRole
] = {
    "admin",
    "member",
}


def check_list_invitations_response_result_item_role(
    value: str,
) -> ListInvitationsResponseResultItemRole:
    if value in LIST_INVITATIONS_RESPONSE_RESULT_ITEM_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INVITATIONS_RESPONSE_RESULT_ITEM_ROLE_VALUES!r}"
    )
