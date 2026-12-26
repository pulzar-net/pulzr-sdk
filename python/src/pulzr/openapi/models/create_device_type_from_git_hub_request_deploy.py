from typing import Literal

CreateDeviceTypeFromGitHubRequestDeploy = Literal["auto", "manual"]

CREATE_DEVICE_TYPE_FROM_GIT_HUB_REQUEST_DEPLOY_VALUES: set[
    CreateDeviceTypeFromGitHubRequestDeploy
] = {
    "auto",
    "manual",
}


def check_create_device_type_from_git_hub_request_deploy(
    value: str,
) -> CreateDeviceTypeFromGitHubRequestDeploy:
    if value in CREATE_DEVICE_TYPE_FROM_GIT_HUB_REQUEST_DEPLOY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_DEVICE_TYPE_FROM_GIT_HUB_REQUEST_DEPLOY_VALUES!r}"
    )
