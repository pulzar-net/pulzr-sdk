from typing import Literal

MeOrgParentAccessType0 = Literal["managed", "private"]

ME_ORG_PARENT_ACCESS_TYPE_0_VALUES: set[MeOrgParentAccessType0] = {
    "managed",
    "private",
}


def check_me_org_parent_access_type_0(value: str) -> MeOrgParentAccessType0:
    if value in ME_ORG_PARENT_ACCESS_TYPE_0_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ME_ORG_PARENT_ACCESS_TYPE_0_VALUES!r}"
    )
