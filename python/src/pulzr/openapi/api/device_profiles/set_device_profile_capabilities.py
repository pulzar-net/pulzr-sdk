from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.set_device_profile_capabilities_request import (
    SetDeviceProfileCapabilitiesRequest,
)
from ...models.set_device_profile_capabilities_response import (
    SetDeviceProfileCapabilitiesResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    profile_id: UUID,
    *,
    body: SetDeviceProfileCapabilitiesRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/device-profiles/{profile_id}/capabilities".format(
            profile_id=quote(str(profile_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | SetDeviceProfileCapabilitiesResponse | None:
    if response.status_code == 200:
        response_200 = SetDeviceProfileCapabilitiesResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | QuotaError | SetDeviceProfileCapabilitiesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetDeviceProfileCapabilitiesRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | SetDeviceProfileCapabilitiesResponse]:
    """Change Class B and C, relay, or firmware-update settings

     Org admin. Send only the sections to change; every other profile field is left as the LNS has it.
    Ping-slot periodicity 0 to 7; Class B and C timeouts 1 to 3600 seconds; firmware-update packages on
    distinct ports 1 to 223 (defaults 202, 201, 200).

    Args:
        profile_id (UUID):  Example: 44444444-4444-4444-4444-444444444444.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceProfileCapabilitiesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | SetDeviceProfileCapabilitiesResponse]
    """

    kwargs = _get_kwargs(
        profile_id=profile_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetDeviceProfileCapabilitiesRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | SetDeviceProfileCapabilitiesResponse | None:
    """Change Class B and C, relay, or firmware-update settings

     Org admin. Send only the sections to change; every other profile field is left as the LNS has it.
    Ping-slot periodicity 0 to 7; Class B and C timeouts 1 to 3600 seconds; firmware-update packages on
    distinct ports 1 to 223 (defaults 202, 201, 200).

    Args:
        profile_id (UUID):  Example: 44444444-4444-4444-4444-444444444444.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceProfileCapabilitiesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | SetDeviceProfileCapabilitiesResponse
    """

    return sync_detailed(
        profile_id=profile_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetDeviceProfileCapabilitiesRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | SetDeviceProfileCapabilitiesResponse]:
    """Change Class B and C, relay, or firmware-update settings

     Org admin. Send only the sections to change; every other profile field is left as the LNS has it.
    Ping-slot periodicity 0 to 7; Class B and C timeouts 1 to 3600 seconds; firmware-update packages on
    distinct ports 1 to 223 (defaults 202, 201, 200).

    Args:
        profile_id (UUID):  Example: 44444444-4444-4444-4444-444444444444.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceProfileCapabilitiesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | SetDeviceProfileCapabilitiesResponse]
    """

    kwargs = _get_kwargs(
        profile_id=profile_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    profile_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetDeviceProfileCapabilitiesRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | SetDeviceProfileCapabilitiesResponse | None:
    """Change Class B and C, relay, or firmware-update settings

     Org admin. Send only the sections to change; every other profile field is left as the LNS has it.
    Ping-slot periodicity 0 to 7; Class B and C timeouts 1 to 3600 seconds; firmware-update packages on
    distinct ports 1 to 223 (defaults 202, 201, 200).

    Args:
        profile_id (UUID):  Example: 44444444-4444-4444-4444-444444444444.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceProfileCapabilitiesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | SetDeviceProfileCapabilitiesResponse
    """

    return (
        await asyncio_detailed(
            profile_id=profile_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
