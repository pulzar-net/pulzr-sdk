from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_device_profiles_response import ListDeviceProfilesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_device_type_id: str | Unset = UNSET
    if not isinstance(device_type_id, Unset):
        json_device_type_id = str(device_type_id)
    params["deviceTypeId"] = json_device_type_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/device-profiles",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListDeviceProfilesResponse | None:
    if response.status_code == 200:
        response_200 = ListDeviceProfilesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListDeviceProfilesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListDeviceProfilesResponse]:
    """The organization's device profiles

     With `deviceTypeId`, the profiles that type's codec is deployed to, each with its capabilities
    (the shape `GET /api/v1/device-profiles/{profileId}` returns) and `codec`: the revision the
    profile decodes with (`deployed`, a short commit id, and `deployedAt`) and `current`, false
    when the type has a newer revision. The newer revision's id is not given; deploying with no
    `commit` (`POST /api/v1/device-types/{deviceTypeId}/deploy`) takes it, for an organization that
    may only use the type too. Without it, every profile in the
    organization, each with the device type deployed to it most recently: `deviceTypeName` is what
    the console calls a device on that profile, null where no type is deployed.

    Args:
        device_type_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDeviceProfilesResponse]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListDeviceProfilesResponse | None:
    """The organization's device profiles

     With `deviceTypeId`, the profiles that type's codec is deployed to, each with its capabilities
    (the shape `GET /api/v1/device-profiles/{profileId}` returns) and `codec`: the revision the
    profile decodes with (`deployed`, a short commit id, and `deployedAt`) and `current`, false
    when the type has a newer revision. The newer revision's id is not given; deploying with no
    `commit` (`POST /api/v1/device-types/{deviceTypeId}/deploy`) takes it, for an organization that
    may only use the type too. Without it, every profile in the
    organization, each with the device type deployed to it most recently: `deviceTypeName` is what
    the console calls a device on that profile, null where no type is deployed.

    Args:
        device_type_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDeviceProfilesResponse
    """

    return sync_detailed(
        client=client,
        device_type_id=device_type_id,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListDeviceProfilesResponse]:
    """The organization's device profiles

     With `deviceTypeId`, the profiles that type's codec is deployed to, each with its capabilities
    (the shape `GET /api/v1/device-profiles/{profileId}` returns) and `codec`: the revision the
    profile decodes with (`deployed`, a short commit id, and `deployedAt`) and `current`, false
    when the type has a newer revision. The newer revision's id is not given; deploying with no
    `commit` (`POST /api/v1/device-types/{deviceTypeId}/deploy`) takes it, for an organization that
    may only use the type too. Without it, every profile in the
    organization, each with the device type deployed to it most recently: `deviceTypeName` is what
    the console calls a device on that profile, null where no type is deployed.

    Args:
        device_type_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDeviceProfilesResponse]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    device_type_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListDeviceProfilesResponse | None:
    """The organization's device profiles

     With `deviceTypeId`, the profiles that type's codec is deployed to, each with its capabilities
    (the shape `GET /api/v1/device-profiles/{profileId}` returns) and `codec`: the revision the
    profile decodes with (`deployed`, a short commit id, and `deployedAt`) and `current`, false
    when the type has a newer revision. The newer revision's id is not given; deploying with no
    `commit` (`POST /api/v1/device-types/{deviceTypeId}/deploy`) takes it, for an organization that
    may only use the type too. Without it, every profile in the
    organization, each with the device type deployed to it most recently: `deviceTypeName` is what
    the console calls a device on that profile, null where no type is deployed.

    Args:
        device_type_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDeviceProfilesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            device_type_id=device_type_id,
            x_active_org=x_active_org,
        )
    ).parsed
