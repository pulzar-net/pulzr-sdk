from typing import Literal

SetMemberRoleRequestRole = Literal["admin", "member"]

SET_MEMBER_ROLE_REQUEST_ROLE_VALUES: set[SetMemberRoleRequestRole] = {
    "admin",
    "member",
}


def check_set_member_role_request_role(value: str) -> SetMemberRoleRequestRole:
    if value in SET_MEMBER_ROLE_REQUEST_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SET_MEMBER_ROLE_REQUEST_ROLE_VALUES!r}"
    )
