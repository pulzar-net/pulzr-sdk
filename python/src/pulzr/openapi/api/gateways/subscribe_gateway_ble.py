from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.gatt_step import GattStep
from ...models.quota_error import QuotaError
from ...models.subscribe_gateway_ble_request import SubscribeGatewayBleRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    mac: str,
    *,
    body: SubscribeGatewayBleRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateways/{gateway_id}/ble/{mac}/subscribe".format(
            gateway_id=quote(str(gateway_id), safe=""),
            mac=quote(str(mac), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GattStep | QuotaError | None:
    if response.status_code == 200:
        response_200 = GattStep.from_dict(response.json())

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
) -> Response[Error | GattStep | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubscribeGatewayBleRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GattStep | QuotaError]:
    """Notifications from a characteristic of any Bluetooth device

     Subscribes (kept for the session) and answers what arrived within `seconds`, or the first `count`,
    or up to one containing `untilHex`. What arrives between calls waits on the gateway for the next.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        mac (str):  Example: D4:2F:1C:09:7A:31.
        x_active_org (str | Unset):  Example: usc.
        body (SubscribeGatewayBleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GattStep | QuotaError]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        mac=mac,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubscribeGatewayBleRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GattStep | QuotaError | None:
    """Notifications from a characteristic of any Bluetooth device

     Subscribes (kept for the session) and answers what arrived within `seconds`, or the first `count`,
    or up to one containing `untilHex`. What arrives between calls waits on the gateway for the next.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        mac (str):  Example: D4:2F:1C:09:7A:31.
        x_active_org (str | Unset):  Example: usc.
        body (SubscribeGatewayBleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GattStep | QuotaError
    """

    return sync_detailed(
        gateway_id=gateway_id,
        mac=mac,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubscribeGatewayBleRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GattStep | QuotaError]:
    """Notifications from a characteristic of any Bluetooth device

     Subscribes (kept for the session) and answers what arrived within `seconds`, or the first `count`,
    or up to one containing `untilHex`. What arrives between calls waits on the gateway for the next.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        mac (str):  Example: D4:2F:1C:09:7A:31.
        x_active_org (str | Unset):  Example: usc.
        body (SubscribeGatewayBleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GattStep | QuotaError]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        mac=mac,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubscribeGatewayBleRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GattStep | QuotaError | None:
    """Notifications from a characteristic of any Bluetooth device

     Subscribes (kept for the session) and answers what arrived within `seconds`, or the first `count`,
    or up to one containing `untilHex`. What arrives between calls waits on the gateway for the next.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        mac (str):  Example: D4:2F:1C:09:7A:31.
        x_active_org (str | Unset):  Example: usc.
        body (SubscribeGatewayBleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GattStep | QuotaError
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            mac=mac,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
