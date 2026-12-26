from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_device_stream_response import GetDeviceStreamResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    stream: str,
    *,
    after: int | Unset = -1,
    limit: int | Unset = 100,
    frames: bool | Unset = True,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["after"] = after

    params["limit"] = limit

    params["frames"] = frames

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/devices/{dev_eui}/streams/{stream}".format(
            dev_eui=quote(str(dev_eui), safe=""),
            stream=quote(str(stream), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetDeviceStreamResponse | None:
    if response.status_code == 200:
        response_200 = GetDeviceStreamResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GetDeviceStreamResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dev_eui: str,
    stream: str,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = -1,
    limit: int | Unset = 100,
    frames: bool | Unset = True,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetDeviceStreamResponse]:
    """One stream's batches, in order

     Each batch is `[dt_ms, base64]` frames counted from its `at`, and `decoded`, what the device type's
    codec made of it (null when it made nothing, with `decodeErrors` saying why). Paged by `after`: pass
    the `next` you were given. `frames=false` leaves the raw frames out.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        stream (str):
        after (int | Unset):  Default: -1.
        limit (int | Unset):  Default: 100.
        frames (bool | Unset):  Default: True.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDeviceStreamResponse]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        stream=stream,
        after=after,
        limit=limit,
        frames=frames,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dev_eui: str,
    stream: str,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = -1,
    limit: int | Unset = 100,
    frames: bool | Unset = True,
    x_active_org: str | Unset = UNSET,
) -> Error | GetDeviceStreamResponse | None:
    """One stream's batches, in order

     Each batch is `[dt_ms, base64]` frames counted from its `at`, and `decoded`, what the device type's
    codec made of it (null when it made nothing, with `decodeErrors` saying why). Paged by `after`: pass
    the `next` you were given. `frames=false` leaves the raw frames out.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        stream (str):
        after (int | Unset):  Default: -1.
        limit (int | Unset):  Default: 100.
        frames (bool | Unset):  Default: True.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDeviceStreamResponse
    """

    return sync_detailed(
        dev_eui=dev_eui,
        stream=stream,
        client=client,
        after=after,
        limit=limit,
        frames=frames,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    stream: str,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = -1,
    limit: int | Unset = 100,
    frames: bool | Unset = True,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetDeviceStreamResponse]:
    """One stream's batches, in order

     Each batch is `[dt_ms, base64]` frames counted from its `at`, and `decoded`, what the device type's
    codec made of it (null when it made nothing, with `decodeErrors` saying why). Paged by `after`: pass
    the `next` you were given. `frames=false` leaves the raw frames out.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        stream (str):
        after (int | Unset):  Default: -1.
        limit (int | Unset):  Default: 100.
        frames (bool | Unset):  Default: True.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDeviceStreamResponse]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        stream=stream,
        after=after,
        limit=limit,
        frames=frames,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    stream: str,
    *,
    client: AuthenticatedClient | Client,
    after: int | Unset = -1,
    limit: int | Unset = 100,
    frames: bool | Unset = True,
    x_active_org: str | Unset = UNSET,
) -> Error | GetDeviceStreamResponse | None:
    """One stream's batches, in order

     Each batch is `[dt_ms, base64]` frames counted from its `at`, and `decoded`, what the device type's
    codec made of it (null when it made nothing, with `decodeErrors` saying why). Paged by `after`: pass
    the `next` you were given. `frames=false` leaves the raw frames out.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        stream (str):
        after (int | Unset):  Default: -1.
        limit (int | Unset):  Default: 100.
        frames (bool | Unset):  Default: True.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDeviceStreamResponse
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            stream=stream,
            client=client,
            after=after,
            limit=limit,
            frames=frames,
            x_active_org=x_active_org,
        )
    ).parsed
