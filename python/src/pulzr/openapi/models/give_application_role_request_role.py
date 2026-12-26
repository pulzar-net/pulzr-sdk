from typing import Literal

GiveApplicationRoleRequestRole = Literal["operator", "owner", "viewer"]

GIVE_APPLICATION_ROLE_REQUEST_ROLE_VALUES: set[GiveApplicationRoleRequestRole] = {
    "operator",
    "owner",
    "viewer",
}


def check_give_application_role_request_role(
    value: str,
) -> GiveApplicationRoleRequestRole:
    if value in GIVE_APPLICATION_ROLE_REQUEST_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GIVE_APPLICATION_ROLE_REQUEST_ROLE_VALUES!r}"
    )
