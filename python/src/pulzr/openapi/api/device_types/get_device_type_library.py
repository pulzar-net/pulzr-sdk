from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.library_pin import LibraryPin
from ...types import Response


def _get_kwargs(
    device_type_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/device-types/{device_type_id}/library".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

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
) -> Response[Any | LibraryPin]:
    """A device type's device library release

     The release of the device library an imported type runs, whether a newer one is out, and its
    revisions.

    Args:
        device_type_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LibraryPin]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Any | LibraryPin | None:
    """A device type's device library release

     The release of the device library an imported type runs, whether a newer one is out, and its
    revisions.

    Args:
        device_type_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LibraryPin
    """

    return sync_detailed(
        device_type_id=device_type_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | LibraryPin]:
    """A device type's device library release

     The release of the device library an imported type runs, whether a newer one is out, and its
    revisions.

    Args:
        device_type_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LibraryPin]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Any | LibraryPin | None:
    """A device type's device library release

     The release of the device library an imported type runs, whether a newer one is out, and its
    revisions.

    Args:
        device_type_id (UUID):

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
        )
    ).parsed
