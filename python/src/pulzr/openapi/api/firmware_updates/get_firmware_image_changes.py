from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_firmware_image_changes_response import (
    GetFirmwareImageChangesResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    image_id: UUID,
    *,
    since: UUID,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_since = str(since)
    params["since"] = json_since

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/firmware/images/{image_id}/changes".format(
            image_id=quote(str(image_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetFirmwareImageChangesResponse | None:
    if response.status_code == 200:
        response_200 = GetFirmwareImageChangesResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | GetFirmwareImageChangesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    since: UUID,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetFirmwareImageChangesResponse]:
    """The commits between two images from GitHub

     The commits from image `since` (what a device runs) to this one, newest first, from the device
    type's linked repository. `commits` is null when either image is not from GitHub or the type is
    not linked; `status` is GitHub's compare status (behind for an older image).

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        since (UUID):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetFirmwareImageChangesResponse]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        since=since,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    since: UUID,
    x_active_org: str | Unset = UNSET,
) -> Error | GetFirmwareImageChangesResponse | None:
    """The commits between two images from GitHub

     The commits from image `since` (what a device runs) to this one, newest first, from the device
    type's linked repository. `commits` is null when either image is not from GitHub or the type is
    not linked; `status` is GitHub's compare status (behind for an older image).

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        since (UUID):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetFirmwareImageChangesResponse
    """

    return sync_detailed(
        image_id=image_id,
        client=client,
        since=since,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    since: UUID,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetFirmwareImageChangesResponse]:
    """The commits between two images from GitHub

     The commits from image `since` (what a device runs) to this one, newest first, from the device
    type's linked repository. `commits` is null when either image is not from GitHub or the type is
    not linked; `status` is GitHub's compare status (behind for an older image).

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        since (UUID):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetFirmwareImageChangesResponse]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        since=since,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    since: UUID,
    x_active_org: str | Unset = UNSET,
) -> Error | GetFirmwareImageChangesResponse | None:
    """The commits between two images from GitHub

     The commits from image `since` (what a device runs) to this one, newest first, from the device
    type's linked repository. `commits` is null when either image is not from GitHub or the type is
    not linked; `status` is GitHub's compare status (behind for an older image).

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        since (UUID):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetFirmwareImageChangesResponse
    """

    return (
        await asyncio_detailed(
            image_id=image_id,
            client=client,
            since=since,
            x_active_org=x_active_org,
        )
    ).parsed
