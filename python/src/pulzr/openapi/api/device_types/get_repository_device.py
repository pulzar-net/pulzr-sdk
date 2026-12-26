from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_repository_device_source import (
    GetRepositoryDeviceSource,
)
from ...models.repository_device import RepositoryDevice
from ...types import UNSET, Response, Unset


def _get_kwargs(
    vendor: str,
    device: str,
    *,
    source: GetRepositoryDeviceSource | Unset = UNSET,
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
        "url": "/api/v1/device-repo/vendors/{vendor}/{device}".format(
            vendor=quote(str(vendor), safe=""),
            device=quote(str(device), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | RepositoryDevice | None:
    if response.status_code == 200:
        response_200 = RepositoryDevice.from_dict(response.json())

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
) -> Response[Error | RepositoryDevice]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    vendor: str,
    device: str,
    *,
    client: AuthenticatedClient | Client,
    source: GetRepositoryDeviceSource | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RepositoryDevice]:
    """A repository device and its decoder

     Regions, profiles, the decoder source and its worked examples. The decoder is `decodeUplink(input)`,
    the contract the console's sandbox calls, so it runs unmodified. `decoder` is null when the
    repository ships none.

    Args:
        vendor (str):  Example: dragino.
        device (str):  Example: lht65n.
        source (GetRepositoryDeviceSource | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RepositoryDevice]
    """

    kwargs = _get_kwargs(
        vendor=vendor,
        device=device,
        source=source,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    vendor: str,
    device: str,
    *,
    client: AuthenticatedClient | Client,
    source: GetRepositoryDeviceSource | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | RepositoryDevice | None:
    """A repository device and its decoder

     Regions, profiles, the decoder source and its worked examples. The decoder is `decodeUplink(input)`,
    the contract the console's sandbox calls, so it runs unmodified. `decoder` is null when the
    repository ships none.

    Args:
        vendor (str):  Example: dragino.
        device (str):  Example: lht65n.
        source (GetRepositoryDeviceSource | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RepositoryDevice
    """

    return sync_detailed(
        vendor=vendor,
        device=device,
        client=client,
        source=source,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    vendor: str,
    device: str,
    *,
    client: AuthenticatedClient | Client,
    source: GetRepositoryDeviceSource | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RepositoryDevice]:
    """A repository device and its decoder

     Regions, profiles, the decoder source and its worked examples. The decoder is `decodeUplink(input)`,
    the contract the console's sandbox calls, so it runs unmodified. `decoder` is null when the
    repository ships none.

    Args:
        vendor (str):  Example: dragino.
        device (str):  Example: lht65n.
        source (GetRepositoryDeviceSource | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RepositoryDevice]
    """

    kwargs = _get_kwargs(
        vendor=vendor,
        device=device,
        source=source,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    vendor: str,
    device: str,
    *,
    client: AuthenticatedClient | Client,
    source: GetRepositoryDeviceSource | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | RepositoryDevice | None:
    """A repository device and its decoder

     Regions, profiles, the decoder source and its worked examples. The decoder is `decodeUplink(input)`,
    the contract the console's sandbox calls, so it runs unmodified. `decoder` is null when the
    repository ships none.

    Args:
        vendor (str):  Example: dragino.
        device (str):  Example: lht65n.
        source (GetRepositoryDeviceSource | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RepositoryDevice
    """

    return (
        await asyncio_detailed(
            vendor=vendor,
            device=device,
            client=client,
            source=source,
            x_active_org=x_active_org,
        )
    ).parsed
