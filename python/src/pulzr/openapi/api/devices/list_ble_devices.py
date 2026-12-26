from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_ble_devices_response import ListBleDevicesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_application_id: str | Unset = UNSET
    if not isinstance(application_id, Unset):
        json_application_id = str(application_id)
    params["applicationId"] = json_application_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/ble-devices",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListBleDevicesResponse | None:
    if response.status_code == 200:
        response_200 = ListBleDevicesResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | ListBleDevicesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListBleDevicesResponse]:
    """Registered Bluetooth beacons

     Every beacon in the organization's tenant, by name. LoRaWAN devices are
    listed by the LNS-compatible API at `/api/chirpstack/devices`; registering a beacon
    is `POST /api/v1/provisioning/devices`.

    Args:
        application_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListBleDevicesResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListBleDevicesResponse | None:
    """Registered Bluetooth beacons

     Every beacon in the organization's tenant, by name. LoRaWAN devices are
    listed by the LNS-compatible API at `/api/chirpstack/devices`; registering a beacon
    is `POST /api/v1/provisioning/devices`.

    Args:
        application_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListBleDevicesResponse
    """

    return sync_detailed(
        client=client,
        application_id=application_id,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListBleDevicesResponse]:
    """Registered Bluetooth beacons

     Every beacon in the organization's tenant, by name. LoRaWAN devices are
    listed by the LNS-compatible API at `/api/chirpstack/devices`; registering a beacon
    is `POST /api/v1/provisioning/devices`.

    Args:
        application_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListBleDevicesResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    application_id: UUID | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListBleDevicesResponse | None:
    """Registered Bluetooth beacons

     Every beacon in the organization's tenant, by name. LoRaWAN devices are
    listed by the LNS-compatible API at `/api/chirpstack/devices`; registering a beacon
    is `POST /api/v1/provisioning/devices`.

    Args:
        application_id (UUID | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListBleDevicesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            application_id=application_id,
            x_active_org=x_active_org,
        )
    ).parsed
