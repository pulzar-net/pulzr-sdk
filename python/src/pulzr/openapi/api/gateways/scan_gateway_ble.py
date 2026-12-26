from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.gatt_step import GattStep
from ...models.quota_error import QuotaError
from ...models.scan_gateway_ble_request import ScanGatewayBleRequest
from ...models.scan_gateway_ble_response_200 import ScanGatewayBleResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    *,
    body: ScanGatewayBleRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateways/{gateway_id}/ble/scan".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GattStep | QuotaError | ScanGatewayBleResponse200 | None:
    if response.status_code == 200:
        response_200 = ScanGatewayBleResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = GattStep.from_dict(response.json())

        return response_202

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
) -> Response[Error | GattStep | QuotaError | ScanGatewayBleResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ScanGatewayBleRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GattStep | QuotaError | ScanGatewayBleResponse200]:
    """Scan: every Bluetooth device a gateway hears, registered or not

     Opens a 10 minute window in which the PulzrOS gateway reports every advert it hears, without its
    sniffing rules, and answers what it reported in the last `seconds`: MAC, RSSI, name, company ids,
    services, manufacturer and service data as hex, and the whole advert. When `justStarted`, the
    gateway is told within 30 s: ask again after that. Needs manage on the gateway.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (ScanGatewayBleRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GattStep | QuotaError | ScanGatewayBleResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ScanGatewayBleRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GattStep | QuotaError | ScanGatewayBleResponse200 | None:
    """Scan: every Bluetooth device a gateway hears, registered or not

     Opens a 10 minute window in which the PulzrOS gateway reports every advert it hears, without its
    sniffing rules, and answers what it reported in the last `seconds`: MAC, RSSI, name, company ids,
    services, manufacturer and service data as hex, and the whole advert. When `justStarted`, the
    gateway is told within 30 s: ask again after that. Needs manage on the gateway.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (ScanGatewayBleRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GattStep | QuotaError | ScanGatewayBleResponse200
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ScanGatewayBleRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GattStep | QuotaError | ScanGatewayBleResponse200]:
    """Scan: every Bluetooth device a gateway hears, registered or not

     Opens a 10 minute window in which the PulzrOS gateway reports every advert it hears, without its
    sniffing rules, and answers what it reported in the last `seconds`: MAC, RSSI, name, company ids,
    services, manufacturer and service data as hex, and the whole advert. When `justStarted`, the
    gateway is told within 30 s: ask again after that. Needs manage on the gateway.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (ScanGatewayBleRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GattStep | QuotaError | ScanGatewayBleResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ScanGatewayBleRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GattStep | QuotaError | ScanGatewayBleResponse200 | None:
    """Scan: every Bluetooth device a gateway hears, registered or not

     Opens a 10 minute window in which the PulzrOS gateway reports every advert it hears, without its
    sniffing rules, and answers what it reported in the last `seconds`: MAC, RSSI, name, company ids,
    services, manufacturer and service data as hex, and the whole advert. When `justStarted`, the
    gateway is told within 30 s: ask again after that. Needs manage on the gateway.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (ScanGatewayBleRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GattStep | QuotaError | ScanGatewayBleResponse200
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
