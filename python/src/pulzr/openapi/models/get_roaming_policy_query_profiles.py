from typing import Literal

GetRoamingPolicyQueryProfiles = Literal["1", "true"]

GET_ROAMING_POLICY_QUERY_PROFILES_VALUES: set[GetRoamingPolicyQueryProfiles] = {
    "1",
    "true",
}


def check_get_roaming_policy_query_profiles(
    value: str,
) -> GetRoamingPolicyQueryProfiles:
    if value in GET_ROAMING_POLICY_QUERY_PROFILES_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ROAMING_POLICY_QUERY_PROFILES_VALUES!r}"
    )
