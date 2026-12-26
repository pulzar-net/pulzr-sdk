from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.library_pin import LibraryPin
from ...models.update_device_type_library_request import UpdateDeviceTypeLibraryRequest
from ...types import Response


def _get_kwargs(
    device_type_id: UUID,
    *,
    body: UpdateDeviceTypeLibraryRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/device-types/{device_type_id}/library".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | LibraryPin | None:
    if response.status_code == 200:
        response_200 = LibraryPin.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | LibraryPin]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDeviceTypeLibraryRequest,
) -> Response[Any | LibraryPin]:
    """Update or roll back a device type's device library release

     `version` imports that release (or `latest`) as a new revision; `commit` goes back to an earlier
    revision; `autoUpdate` takes each new release as it is published. Org admins.

    Args:
        device_type_id (UUID):
        body (UpdateDeviceTypeLibraryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LibraryPin]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDeviceTypeLibraryRequest,
) -> Any | LibraryPin | None:
    """Update or roll back a device type's device library release

     `version` imports that release (or `latest`) as a new revision; `commit` goes back to an earlier
    revision; `autoUpdate` takes each new release as it is published. Org admins.

    Args:
        device_type_id (UUID):
        body (UpdateDeviceTypeLibraryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LibraryPin
    """

    return sync_detailed(
        device_type_id=device_type_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDeviceTypeLibraryRequest,
) -> Response[Any | LibraryPin]:
    """Update or roll back a device type's device library release

     `version` imports that release (or `latest`) as a new revision; `commit` goes back to an earlier
    revision; `autoUpdate` takes each new release as it is published. Org admins.

    Args:
        device_type_id (UUID):
        body (UpdateDeviceTypeLibraryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LibraryPin]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDeviceTypeLibraryRequest,
) -> Any | LibraryPin | None:
    """Update or roll back a device type's device library release

     `version` imports that release (or `latest`) as a new revision; `commit` goes back to an earlier
    revision; `autoUpdate` takes each new release as it is published. Org admins.

    Args:
        device_type_id (UUID):
        body (UpdateDeviceTypeLibraryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LibraryPin
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
            body=body,
        )
    ).parsed
