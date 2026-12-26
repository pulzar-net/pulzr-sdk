from typing import Literal

GetRoamingPolicyProfiles = Literal["1", "true"]

GET_ROAMING_POLICY_PROFILES_VALUES: set[GetRoamingPolicyProfiles] = {
    "1",
    "true",
}


def check_get_roaming_policy_profiles(value: str) -> GetRoamingPolicyProfiles:
    if value in GET_ROAMING_POLICY_PROFILES_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ROAMING_POLICY_PROFILES_VALUES!r}"
    )
