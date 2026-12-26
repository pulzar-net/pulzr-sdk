from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_heard_bluetooth_devices_response import (
    ListHeardBluetoothDevicesResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    device_type: UUID | Unset = UNSET,
    minutes: int | Unset = 15,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_device_type: str | Unset = UNSET
    if not isinstance(device_type, Unset):
        json_device_type = str(device_type)
    params["deviceType"] = json_device_type

    params["minutes"] = minutes

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/provisioning/ble-heard",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListHeardBluetoothDevicesResponse | None:
    if response.status_code == 200:
        response_200 = ListHeardBluetoothDevicesResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | ListHeardBluetoothDevicesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    device_type: UUID | Unset = UNSET,
    minutes: int | Unset = 15,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListHeardBluetoothDevicesResponse]:
    """Bluetooth devices the organization's gateways hear

     Org admin. Grouped by gateway, newest first. With deviceType, each latest
    advert is read by that type's codec and only the ones it reads are listed, with
    what it read (read). Another organization's device is listed as registered,
    without a name.

    Args:
        device_type (UUID | Unset):
        minutes (int | Unset):  Default: 15.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListHeardBluetoothDevicesResponse]
    """

    kwargs = _get_kwargs(
        device_type=device_type,
        minutes=minutes,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    device_type: UUID | Unset = UNSET,
    minutes: int | Unset = 15,
    x_active_org: str | Unset = UNSET,
) -> Error | ListHeardBluetoothDevicesResponse | None:
    """Bluetooth devices the organization's gateways hear

     Org admin. Grouped by gateway, newest first. With deviceType, each latest
    advert is read by that type's codec and only the ones it reads are listed, with
    what it read (read). Another organization's device is listed as registered,
    without a name.

    Args:
        device_type (UUID | Unset):
        minutes (int | Unset):  Default: 15.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListHeardBluetoothDevicesResponse
    """

    return sync_detailed(
        client=client,
        device_type=device_type,
        minutes=minutes,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    device_type: UUID | Unset = UNSET,
    minutes: int | Unset = 15,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListHeardBluetoothDevicesResponse]:
    """Bluetooth devices the organization's gateways hear

     Org admin. Grouped by gateway, newest first. With deviceType, each latest
    advert is read by that type's codec and only the ones it reads are listed, with
    what it read (read). Another organization's device is listed as registered,
    without a name.

    Args:
        device_type (UUID | Unset):
        minutes (int | Unset):  Default: 15.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListHeardBluetoothDevicesResponse]
    """

    kwargs = _get_kwargs(
        device_type=device_type,
        minutes=minutes,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    device_type: UUID | Unset = UNSET,
    minutes: int | Unset = 15,
    x_active_org: str | Unset = UNSET,
) -> Error | ListHeardBluetoothDevicesResponse | None:
    """Bluetooth devices the organization's gateways hear

     Org admin. Grouped by gateway, newest first. With deviceType, each latest
    advert is read by that type's codec and only the ones it reads are listed, with
    what it read (read). Another organization's device is listed as registered,
    without a name.

    Args:
        device_type (UUID | Unset):
        minutes (int | Unset):  Default: 15.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListHeardBluetoothDevicesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            device_type=device_type,
            minutes=minutes,
            x_active_org=x_active_org,
        )
    ).parsed
