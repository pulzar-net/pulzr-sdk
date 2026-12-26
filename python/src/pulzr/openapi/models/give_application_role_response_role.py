from typing import Literal

GiveApplicationRoleResponseRole = Literal["operator", "owner", "viewer"]

GIVE_APPLICATION_ROLE_RESPONSE_ROLE_VALUES: set[GiveApplicationRoleResponseRole] = {
    "operator",
    "owner",
    "viewer",
}


def check_give_application_role_response_role(
    value: str,
) -> GiveApplicationRoleResponseRole:
    if value in GIVE_APPLICATION_ROLE_RESPONSE_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GIVE_APPLICATION_ROLE_RESPONSE_ROLE_VALUES!r}"
    )
