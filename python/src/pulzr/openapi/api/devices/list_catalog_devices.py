from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.catalog_devices import CatalogDevices
from ...models.error import Error
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/catalog/devices",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CatalogDevices | Error | None:
    if response.status_code == 200:
        response_200 = CatalogDevices.from_dict(response.json())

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
) -> Response[CatalogDevices | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[CatalogDevices | Error]:
    """Device catalog listing

     Unauthenticated. Every device the device catalogs hold, as of the last daily count, each with its
    radio, maker, model, name and photo URL where the catalog has one, sorted by maker and name; with
    the count made from the same listing, so the number of devices of a radio here is always its count.
    Public catalog entries only. 503 with `code` `not_counted` before the first count. Limited per
    address; cacheable for an hour.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogDevices | Error]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> CatalogDevices | Error | None:
    """Device catalog listing

     Unauthenticated. Every device the device catalogs hold, as of the last daily count, each with its
    radio, maker, model, name and photo URL where the catalog has one, sorted by maker and name; with
    the count made from the same listing, so the number of devices of a radio here is always its count.
    Public catalog entries only. 503 with `code` `not_counted` before the first count. Limited per
    address; cacheable for an hour.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogDevices | Error
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[CatalogDevices | Error]:
    """Device catalog listing

     Unauthenticated. Every device the device catalogs hold, as of the last daily count, each with its
    radio, maker, model, name and photo URL where the catalog has one, sorted by maker and name; with
    the count made from the same listing, so the number of devices of a radio here is always its count.
    Public catalog entries only. 503 with `code` `not_counted` before the first count. Limited per
    address; cacheable for an hour.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CatalogDevices | Error]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> CatalogDevices | Error | None:
    """Device catalog listing

     Unauthenticated. Every device the device catalogs hold, as of the last daily count, each with its
    radio, maker, model, name and photo URL where the catalog has one, sorted by maker and name; with
    the count made from the same listing, so the number of devices of a radio here is always its count.
    Public catalog entries only. 503 with `code` `not_counted` before the first count. Limited per
    address; cacheable for an hour.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CatalogDevices | Error
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
