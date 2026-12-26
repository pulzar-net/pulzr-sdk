from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.search_repository_devices_response import SearchRepositoryDevicesResponse
from ...models.search_repository_devices_source import (
    SearchRepositoryDevicesSource,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    source: SearchRepositoryDevicesSource | Unset = UNSET,
    q: str,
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

    params["q"] = q

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/device-repo/search",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SearchRepositoryDevicesResponse | None:
    if response.status_code == 200:
        response_200 = SearchRepositoryDevicesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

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
) -> Response[Error | SearchRepositoryDevicesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    source: SearchRepositoryDevicesSource | Unset = UNSET,
    q: str,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SearchRepositoryDevicesResponse]:
    """Search the device repository

     Devices whose vendor and id between them contain every word of `q`, punctuation ignored, so `LHT65N`
    finds `dragino/lht65n` without naming the vendor. At most 50, each naming its `source`. Every
    catalog unless `source` names one, ChirpStack's first; one that cannot be reached is named in
    `unreachable`.

    Args:
        source (SearchRepositoryDevicesSource | Unset):
        q (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchRepositoryDevicesResponse]
    """

    kwargs = _get_kwargs(
        source=source,
        q=q,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    source: SearchRepositoryDevicesSource | Unset = UNSET,
    q: str,
    x_active_org: str | Unset = UNSET,
) -> Error | SearchRepositoryDevicesResponse | None:
    """Search the device repository

     Devices whose vendor and id between them contain every word of `q`, punctuation ignored, so `LHT65N`
    finds `dragino/lht65n` without naming the vendor. At most 50, each naming its `source`. Every
    catalog unless `source` names one, ChirpStack's first; one that cannot be reached is named in
    `unreachable`.

    Args:
        source (SearchRepositoryDevicesSource | Unset):
        q (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchRepositoryDevicesResponse
    """

    return sync_detailed(
        client=client,
        source=source,
        q=q,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    source: SearchRepositoryDevicesSource | Unset = UNSET,
    q: str,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SearchRepositoryDevicesResponse]:
    """Search the device repository

     Devices whose vendor and id between them contain every word of `q`, punctuation ignored, so `LHT65N`
    finds `dragino/lht65n` without naming the vendor. At most 50, each naming its `source`. Every
    catalog unless `source` names one, ChirpStack's first; one that cannot be reached is named in
    `unreachable`.

    Args:
        source (SearchRepositoryDevicesSource | Unset):
        q (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SearchRepositoryDevicesResponse]
    """

    kwargs = _get_kwargs(
        source=source,
        q=q,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    source: SearchRepositoryDevicesSource | Unset = UNSET,
    q: str,
    x_active_org: str | Unset = UNSET,
) -> Error | SearchRepositoryDevicesResponse | None:
    """Search the device repository

     Devices whose vendor and id between them contain every word of `q`, punctuation ignored, so `LHT65N`
    finds `dragino/lht65n` without naming the vendor. At most 50, each naming its `source`. Every
    catalog unless `source` names one, ChirpStack's first; one that cannot be reached is named in
    `unreachable`.

    Args:
        source (SearchRepositoryDevicesSource | Unset):
        q (str):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SearchRepositoryDevicesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            source=source,
            q=q,
            x_active_org=x_active_org,
        )
    ).parsed
