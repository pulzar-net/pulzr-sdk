from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_repository_devices_response import ListRepositoryDevicesResponse
from ...models.list_repository_devices_source import (
    ListRepositoryDevicesSource,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    vendor: str,
    *,
    source: ListRepositoryDevicesSource | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_source: str | Unset = UNSET
    if not isinstance(source, Unset):
        json_source = source

    params["source"] = json_source

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/device-repo/vendors/{vendor}".format(
            vendor=quote(str(vendor), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListRepositoryDevicesResponse | None:
    if response.status_code == 200:
        response_200 = ListRepositoryDevicesResponse.from_dict(response.json())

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListRepositoryDevicesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    vendor: str,
    *,
    client: AuthenticatedClient | Client,
    source: ListRepositoryDevicesSource | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListRepositoryDevicesResponse]:
    """A vendor's devices

     Device ids only; `GET .../vendors/{vendor}/{device}` for the rest.

    Args:
        vendor (str):  Example: dragino.
        source (ListRepositoryDevicesSource | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListRepositoryDevicesResponse]
    """

    kwargs = _get_kwargs(
        vendor=vendor,
        source=source,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    vendor: str,
    *,
    client: AuthenticatedClient | Client,
    source: ListRepositoryDevicesSource | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListRepositoryDevicesResponse | None:
    """A vendor's devices

     Device ids only; `GET .../vendors/{vendor}/{device}` for the rest.

    Args:
        vendor (str):  Example: dragino.
        source (ListRepositoryDevicesSource | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListRepositoryDevicesResponse
    """

    return sync_detailed(
        vendor=vendor,
        client=client,
        source=source,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    vendor: str,
    *,
    client: AuthenticatedClient | Client,
    source: ListRepositoryDevicesSource | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListRepositoryDevicesResponse]:
    """A vendor's devices

     Device ids only; `GET .../vendors/{vendor}/{device}` for the rest.

    Args:
        vendor (str):  Example: dragino.
        source (ListRepositoryDevicesSource | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListRepositoryDevicesResponse]
    """

    kwargs = _get_kwargs(
        vendor=vendor,
        source=source,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    vendor: str,
    *,
    client: AuthenticatedClient | Client,
    source: ListRepositoryDevicesSource | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListRepositoryDevicesResponse | None:
    """A vendor's devices

     Device ids only; `GET .../vendors/{vendor}/{device}` for the rest.

    Args:
        vendor (str):  Example: dragino.
        source (ListRepositoryDevicesSource | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListRepositoryDevicesResponse
    """

    return (
        await asyncio_detailed(
            vendor=vendor,
            client=client,
            source=source,
            x_active_org=x_active_org,
        )
    ).parsed
