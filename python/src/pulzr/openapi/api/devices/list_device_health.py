from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_device_health_response import ListDeviceHealthResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/data/devices/health",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListDeviceHealthResponse | None:
    if response.status_code == 200:
        response_200 = ListDeviceHealthResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListDeviceHealthResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListDeviceHealthResponse]:
    """Which devices are reporting

     Every device that has ever reported, offline-first. A device is
    offline once silent for `missedReports` of its report interval, set on
    the device or estimated from its uplinks; with neither, after
    `offlineAfterMinutes` (default 1440); never sooner than
    `offlineAtLeastMinutes` when set. Each is the device's own, else its
    type's in this org. Devices that have never reported
    are absent, not offline.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDeviceHealthResponse]
    """

    kwargs = _get_kwargs(
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListDeviceHealthResponse | None:
    """Which devices are reporting

     Every device that has ever reported, offline-first. A device is
    offline once silent for `missedReports` of its report interval, set on
    the device or estimated from its uplinks; with neither, after
    `offlineAfterMinutes` (default 1440); never sooner than
    `offlineAtLeastMinutes` when set. Each is the device's own, else its
    type's in this org. Devices that have never reported
    are absent, not offline.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDeviceHealthResponse
    """

    return sync_detailed(
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListDeviceHealthResponse]:
    """Which devices are reporting

     Every device that has ever reported, offline-first. A device is
    offline once silent for `missedReports` of its report interval, set on
    the device or estimated from its uplinks; with neither, after
    `offlineAfterMinutes` (default 1440); never sooner than
    `offlineAtLeastMinutes` when set. Each is the device's own, else its
    type's in this org. Devices that have never reported
    are absent, not offline.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDeviceHealthResponse]
    """

    kwargs = _get_kwargs(
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListDeviceHealthResponse | None:
    """Which devices are reporting

     Every device that has ever reported, offline-first. A device is
    offline once silent for `missedReports` of its report interval, set on
    the device or estimated from its uplinks; with neither, after
    `offlineAfterMinutes` (default 1440); never sooner than
    `offlineAtLeastMinutes` when set. Each is the device's own, else its
    type's in this org. Devices that have never reported
    are absent, not offline.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDeviceHealthResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
