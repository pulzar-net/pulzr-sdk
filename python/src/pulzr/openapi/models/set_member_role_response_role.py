from typing import Literal

SetMemberRoleResponseRole = Literal["admin", "member"]

SET_MEMBER_ROLE_RESPONSE_ROLE_VALUES: set[SetMemberRoleResponseRole] = {
    "admin",
    "member",
}


def check_set_member_role_response_role(value: str) -> SetMemberRoleResponseRole:
    if value in SET_MEMBER_ROLE_RESPONSE_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SET_MEMBER_ROLE_RESPONSE_ROLE_VALUES!r}"
    )
