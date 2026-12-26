from typing import Literal

InviteMemberResponseRole = Literal["admin", "member"]

INVITE_MEMBER_RESPONSE_ROLE_VALUES: set[InviteMemberResponseRole] = {
    "admin",
    "member",
}


def check_invite_member_response_role(value: str) -> InviteMemberResponseRole:
    if value in INVITE_MEMBER_RESPONSE_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INVITE_MEMBER_RESPONSE_ROLE_VALUES!r}"
    )
