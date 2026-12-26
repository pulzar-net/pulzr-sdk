from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_version_response import GetVersionResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/version",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GetVersionResponse | None:
    if response.status_code == 200:
        response_200 = GetVersionResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GetVersionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetVersionResponse]:
    """Build identity and the LNS

     Unauthenticated, so a deploy can be checked without a token. `lns` is whether the network server
    answers and whether this API's key for it still works (`keyValid` is null when the LNS gave no
    answer); cached for 60 seconds.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetVersionResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> GetVersionResponse | None:
    """Build identity and the LNS

     Unauthenticated, so a deploy can be checked without a token. `lns` is whether the network server
    answers and whether this API's key for it still works (`keyValid` is null when the LNS gave no
    answer); cached for 60 seconds.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetVersionResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetVersionResponse]:
    """Build identity and the LNS

     Unauthenticated, so a deploy can be checked without a token. `lns` is whether the network server
    answers and whether this API's key for it still works (`keyValid` is null when the LNS gave no
    answer); cached for 60 seconds.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetVersionResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> GetVersionResponse | None:
    """Build identity and the LNS

     Unauthenticated, so a deploy can be checked without a token. `lns` is whether the network server
    answers and whether this API's key for it still works (`keyValid` is null when the LNS gave no
    answer); cached for 60 seconds.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetVersionResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
