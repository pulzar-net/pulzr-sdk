from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.rotate_vpn_device_request import RotateVpnDeviceRequest
from ...models.vpn_device_made import VpnDeviceMade
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_id: UUID,
    *,
    body: RotateVpnDeviceRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/vpn/devices/{device_id}/rotate".format(
            device_id=quote(str(device_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | VpnDeviceMade | None:
    if response.status_code == 200:
        response_200 = VpnDeviceMade.from_dict(response.json())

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
) -> Response[Error | QuotaError | VpnDeviceMade]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    device_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RotateVpnDeviceRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | VpnDeviceMade]:
    """Give a device a new key

     Org admin (a key needs `gateways:write` and `org:admin`). Same address,
    new key; the old key stops working when the hub applies the change,
    within seconds. As on create, send `publicKey` or get a `privateKey`
    and `config` back once. Audited as `vpn.device.rotate`.

    Args:
        device_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (RotateVpnDeviceRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | VpnDeviceMade]
    """

    kwargs = _get_kwargs(
        device_id=device_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RotateVpnDeviceRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | VpnDeviceMade | None:
    """Give a device a new key

     Org admin (a key needs `gateways:write` and `org:admin`). Same address,
    new key; the old key stops working when the hub applies the change,
    within seconds. As on create, send `publicKey` or get a `privateKey`
    and `config` back once. Audited as `vpn.device.rotate`.

    Args:
        device_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (RotateVpnDeviceRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | VpnDeviceMade
    """

    return sync_detailed(
        device_id=device_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    device_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RotateVpnDeviceRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | VpnDeviceMade]:
    """Give a device a new key

     Org admin (a key needs `gateways:write` and `org:admin`). Same address,
    new key; the old key stops working when the hub applies the change,
    within seconds. As on create, send `publicKey` or get a `privateKey`
    and `config` back once. Audited as `vpn.device.rotate`.

    Args:
        device_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (RotateVpnDeviceRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | VpnDeviceMade]
    """

    kwargs = _get_kwargs(
        device_id=device_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: RotateVpnDeviceRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | VpnDeviceMade | None:
    """Give a device a new key

     Org admin (a key needs `gateways:write` and `org:admin`). Same address,
    new key; the old key stops working when the hub applies the change,
    within seconds. As on create, send `publicKey` or get a `privateKey`
    and `config` back once. Audited as `vpn.device.rotate`.

    Args:
        device_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (RotateVpnDeviceRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | VpnDeviceMade
    """

    return (
        await asyncio_detailed(
            device_id=device_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
