from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.set_relayed_ble_devices_request import SetRelayedBleDevicesRequest
from ...models.set_relayed_ble_devices_response import SetRelayedBleDevicesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    relay_eui: str,
    *,
    body: SetRelayedBleDevicesRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/relays/{relay_eui}/ble-devices".format(
            relay_eui=quote(str(relay_eui), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | SetRelayedBleDevicesResponse | None:
    if response.status_code == 200:
        response_200 = SetRelayedBleDevicesResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | QuotaError | SetRelayedBleDevicesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    relay_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetRelayedBleDevicesRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | SetRelayedBleDevicesResponse]:
    """Replace the Bluetooth sensors a LoRa device relays

     Bluetooth devices of the relay's application. A sensor on another relay's list is
    refused (409); remove it there first. `downlinkIds` are the fPort 11 downlinks that tell
    the relay its list (one per 8 sensors), which it takes at its next uplink.

    Args:
        relay_eui (str):  Example: bc5729038e155fb8.
        x_active_org (str | Unset):  Example: usc.
        body (SetRelayedBleDevicesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | SetRelayedBleDevicesResponse]
    """

    kwargs = _get_kwargs(
        relay_eui=relay_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    relay_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetRelayedBleDevicesRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | SetRelayedBleDevicesResponse | None:
    """Replace the Bluetooth sensors a LoRa device relays

     Bluetooth devices of the relay's application. A sensor on another relay's list is
    refused (409); remove it there first. `downlinkIds` are the fPort 11 downlinks that tell
    the relay its list (one per 8 sensors), which it takes at its next uplink.

    Args:
        relay_eui (str):  Example: bc5729038e155fb8.
        x_active_org (str | Unset):  Example: usc.
        body (SetRelayedBleDevicesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | SetRelayedBleDevicesResponse
    """

    return sync_detailed(
        relay_eui=relay_eui,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    relay_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetRelayedBleDevicesRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | SetRelayedBleDevicesResponse]:
    """Replace the Bluetooth sensors a LoRa device relays

     Bluetooth devices of the relay's application. A sensor on another relay's list is
    refused (409); remove it there first. `downlinkIds` are the fPort 11 downlinks that tell
    the relay its list (one per 8 sensors), which it takes at its next uplink.

    Args:
        relay_eui (str):  Example: bc5729038e155fb8.
        x_active_org (str | Unset):  Example: usc.
        body (SetRelayedBleDevicesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | SetRelayedBleDevicesResponse]
    """

    kwargs = _get_kwargs(
        relay_eui=relay_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    relay_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetRelayedBleDevicesRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | SetRelayedBleDevicesResponse | None:
    """Replace the Bluetooth sensors a LoRa device relays

     Bluetooth devices of the relay's application. A sensor on another relay's list is
    refused (409); remove it there first. `downlinkIds` are the fPort 11 downlinks that tell
    the relay its list (one per 8 sensors), which it takes at its next uplink.

    Args:
        relay_eui (str):  Example: bc5729038e155fb8.
        x_active_org (str | Unset):  Example: usc.
        body (SetRelayedBleDevicesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | SetRelayedBleDevicesResponse
    """

    return (
        await asyncio_detailed(
            relay_eui=relay_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
