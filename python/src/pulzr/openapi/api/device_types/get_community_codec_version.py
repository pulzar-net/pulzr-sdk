from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_community_codec_version_response_200 import (
    GetCommunityCodecVersionResponse200,
)
from ...types import Response


def _get_kwargs(
    device_type_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/device-types/{device_type_id}/community".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | GetCommunityCodecVersionResponse200 | None:
    if response.status_code == 200:
        response_200 = GetCommunityCodecVersionResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | GetCommunityCodecVersionResponse200]:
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
) -> Response[Any | GetCommunityCodecVersionResponse200]:
    """A community codec type's listing and version

     The listing the type came from, the version it is on, the newer one when the index has it, and the
    author's issue tracker.

    Args:
        device_type_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetCommunityCodecVersionResponse200]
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
) -> Any | GetCommunityCodecVersionResponse200 | None:
    """A community codec type's listing and version

     The listing the type came from, the version it is on, the newer one when the index has it, and the
    author's issue tracker.

    Args:
        device_type_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetCommunityCodecVersionResponse200
    """

    return sync_detailed(
        device_type_id=device_type_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | GetCommunityCodecVersionResponse200]:
    """A community codec type's listing and version

     The listing the type came from, the version it is on, the newer one when the index has it, and the
    author's issue tracker.

    Args:
        device_type_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetCommunityCodecVersionResponse200]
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
) -> Any | GetCommunityCodecVersionResponse200 | None:
    """A community codec type's listing and version

     The listing the type came from, the version it is on, the newer one when the index has it, and the
    author's issue tracker.

    Args:
        device_type_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetCommunityCodecVersionResponse200
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
        )
    ).parsed
