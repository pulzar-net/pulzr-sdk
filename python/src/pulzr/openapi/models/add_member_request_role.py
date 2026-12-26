from typing import Literal

AddMemberRequestRole = Literal["admin", "member"]

ADD_MEMBER_REQUEST_ROLE_VALUES: set[AddMemberRequestRole] = {
    "admin",
    "member",
}


def check_add_member_request_role(value: str) -> AddMemberRequestRole:
    if value in ADD_MEMBER_REQUEST_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADD_MEMBER_REQUEST_ROLE_VALUES!r}"
    )
