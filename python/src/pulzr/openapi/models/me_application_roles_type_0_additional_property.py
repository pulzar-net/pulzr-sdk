from typing import Literal

MeApplicationRolesType0AdditionalProperty = Literal["operator", "owner", "viewer"]

ME_APPLICATION_ROLES_TYPE_0_ADDITIONAL_PROPERTY_VALUES: set[
    MeApplicationRolesType0AdditionalProperty
] = {
    "operator",
    "owner",
    "viewer",
}


def check_me_application_roles_type_0_additional_property(
    value: str,
) -> MeApplicationRolesType0AdditionalProperty:
    if value in ME_APPLICATION_ROLES_TYPE_0_ADDITIONAL_PROPERTY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ME_APPLICATION_ROLES_TYPE_0_ADDITIONAL_PROPERTY_VALUES!r}"
    )
