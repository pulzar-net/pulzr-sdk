from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.catalog_counts import CatalogCounts
from ...models.error import Error
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/catalog/counts",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CatalogCounts | Error | None:
    if response.status_code == 200:
        response_200 = CatalogCounts.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CatalogCounts | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[CatalogCounts | Error]:
    """Device catalog counts

     Unauthenticated. How many devices and vendors the device catalogs hold, by radio, as of the last
    daily count. LoRaWAN counts each device once across its catalogs. 503 with `code` `not_counted`
    before the first count. Limited per address.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogCounts | Error]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> CatalogCounts | Error | None:
    """Device catalog counts

     Unauthenticated. How many devices and vendors the device catalogs hold, by radio, as of the last
    daily count. LoRaWAN counts each device once across its catalogs. 503 with `code` `not_counted`
    before the first count. Limited per address.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogCounts | Error
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[CatalogCounts | Error]:
    """Device catalog counts

     Unauthenticated. How many devices and vendors the device catalogs hold, by radio, as of the last
    daily count. LoRaWAN counts each device once across its catalogs. 503 with `code` `not_counted`
    before the first count. Limited per address.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogCounts | Error]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> CatalogCounts | Error | None:
    """Device catalog counts

     Unauthenticated. How many devices and vendors the device catalogs hold, by radio, as of the last
    daily count. LoRaWAN counts each device once across its catalogs. 503 with `code` `not_counted`
    before the first count. Limited per address.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogCounts | Error
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
