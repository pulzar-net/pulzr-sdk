from typing import Literal

GrantPartnerAccessRequestRole = Literal["admin", "view"]

GRANT_PARTNER_ACCESS_REQUEST_ROLE_VALUES: set[GrantPartnerAccessRequestRole] = {
    "admin",
    "view",
}


def check_grant_partner_access_request_role(
    value: str,
) -> GrantPartnerAccessRequestRole:
    if value in GRANT_PARTNER_ACCESS_REQUEST_ROLE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GRANT_PARTNER_ACCESS_REQUEST_ROLE_VALUES!r}"
    )
