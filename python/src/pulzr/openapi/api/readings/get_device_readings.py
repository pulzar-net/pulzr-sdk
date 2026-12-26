from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_readings import DeviceReadings
from ...models.error import Error
from ...models.get_device_readings_from import (
    GetDeviceReadingsFrom,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    from_: GetDeviceReadingsFrom | Unset = "now-24h",
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_

    params["from"] = json_from_

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/devices/{dev_eui}/readings".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceReadings | Error | None:
    if response.status_code == 200:
        response_200 = DeviceReadings.from_dict(response.json())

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
) -> Response[DeviceReadings | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    from_: GetDeviceReadingsFrom | Unset = "now-24h",
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceReadings | Error]:
    """One device's recent readings beside its raw fields

     `readings` is the newest value of each quantity in the window; `rows`
    is each uplink, newest first, with its canonical readings and the
    decoded object they came from. A wrong reading is diagnosed from the
    raw field next to it. 404 for a device this org has never heard or
    registered.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        from_ (GetDeviceReadingsFrom | Unset):  Default: 'now-24h'.
        limit (int | Unset):  Default: 100.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceReadings | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        from_=from_,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    from_: GetDeviceReadingsFrom | Unset = "now-24h",
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> DeviceReadings | Error | None:
    """One device's recent readings beside its raw fields

     `readings` is the newest value of each quantity in the window; `rows`
    is each uplink, newest first, with its canonical readings and the
    decoded object they came from. A wrong reading is diagnosed from the
    raw field next to it. 404 for a device this org has never heard or
    registered.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        from_ (GetDeviceReadingsFrom | Unset):  Default: 'now-24h'.
        limit (int | Unset):  Default: 100.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceReadings | Error
    """

    return sync_detailed(
        dev_eui=dev_eui,
        client=client,
        from_=from_,
        limit=limit,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    from_: GetDeviceReadingsFrom | Unset = "now-24h",
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceReadings | Error]:
    """One device's recent readings beside its raw fields

     `readings` is the newest value of each quantity in the window; `rows`
    is each uplink, newest first, with its canonical readings and the
    decoded object they came from. A wrong reading is diagnosed from the
    raw field next to it. 404 for a device this org has never heard or
    registered.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        from_ (GetDeviceReadingsFrom | Unset):  Default: 'now-24h'.
        limit (int | Unset):  Default: 100.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceReadings | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        from_=from_,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    from_: GetDeviceReadingsFrom | Unset = "now-24h",
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> DeviceReadings | Error | None:
    """One device's recent readings beside its raw fields

     `readings` is the newest value of each quantity in the window; `rows`
    is each uplink, newest first, with its canonical readings and the
    decoded object they came from. A wrong reading is diagnosed from the
    raw field next to it. 404 for a device this org has never heard or
    registered.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        from_ (GetDeviceReadingsFrom | Unset):  Default: 'now-24h'.
        limit (int | Unset):  Default: 100.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceReadings | Error
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            from_=from_,
            limit=limit,
            x_active_org=x_active_org,
        )
    ).parsed
