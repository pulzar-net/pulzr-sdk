from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_lns_drift_response import GetLnsDriftResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/lns/drift",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetLnsDriftResponse | None:
    if response.status_code == 200:
        response_200 = GetLnsDriftResponse.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GetLnsDriftResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | GetLnsDriftResponse]:
    """Where the LNS disagrees with the platform

     Network staff only; not available to API keys, an organization's own people or a platform. Compares
    net-db with the network server and reports drift without changing either: an organization without
    exactly one tenant, a tenant without an organization, a device type's deployed profile the LNS
    lacks, a claimed device the LNS lacks or holds in another tenant, a tenant's gateway permission that
    differs from the organization's quota. Run live; the hourly task logs the same findings. Every
    finding is a bug to file.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLnsDriftResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | GetLnsDriftResponse | None:
    """Where the LNS disagrees with the platform

     Network staff only; not available to API keys, an organization's own people or a platform. Compares
    net-db with the network server and reports drift without changing either: an organization without
    exactly one tenant, a tenant without an organization, a device type's deployed profile the LNS
    lacks, a claimed device the LNS lacks or holds in another tenant, a tenant's gateway permission that
    differs from the organization's quota. Run live; the hourly task logs the same findings. Every
    finding is a bug to file.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLnsDriftResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | GetLnsDriftResponse]:
    """Where the LNS disagrees with the platform

     Network staff only; not available to API keys, an organization's own people or a platform. Compares
    net-db with the network server and reports drift without changing either: an organization without
    exactly one tenant, a tenant without an organization, a device type's deployed profile the LNS
    lacks, a claimed device the LNS lacks or holds in another tenant, a tenant's gateway permission that
    differs from the organization's quota. Run live; the hourly task logs the same findings. Every
    finding is a bug to file.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLnsDriftResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | GetLnsDriftResponse | None:
    """Where the LNS disagrees with the platform

     Network staff only; not available to API keys, an organization's own people or a platform. Compares
    net-db with the network server and reports drift without changing either: an organization without
    exactly one tenant, a tenant without an organization, a device type's deployed profile the LNS
    lacks, a claimed device the LNS lacks or holds in another tenant, a tenant's gateway permission that
    differs from the organization's quota. Run live; the hourly task logs the same findings. Every
    finding is a bug to file.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLnsDriftResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
