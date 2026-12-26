from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.update_vpn_device_request import UpdateVpnDeviceRequest
from ...models.vpn_device import VpnDevice
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_id: UUID,
    *,
    body: UpdateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/vpn/devices/{device_id}".format(
            device_id=quote(str(device_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | VpnDevice | None:
    if response.status_code == 200:
        response_200 = VpnDevice.from_dict(response.json())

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
) -> Response[Error | VpnDevice]:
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
    body: UpdateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | VpnDevice]:
    """Rename, re-own, re-date, disable or enable a device

     Org admin (a key needs `gateways:write` and `org:admin`). A field left
    out is left alone; `expiresAt` null is never. A disabled device keeps
    its address and key and is dropped by the hub until enabled.
    Audited as `vpn.device.rename`, `.owner`, `.expiry`, `.disable` or
    `.enable`.

    Args:
        device_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateVpnDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VpnDevice]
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
    body: UpdateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | VpnDevice | None:
    """Rename, re-own, re-date, disable or enable a device

     Org admin (a key needs `gateways:write` and `org:admin`). A field left
    out is left alone; `expiresAt` null is never. A disabled device keeps
    its address and key and is dropped by the hub until enabled.
    Audited as `vpn.device.rename`, `.owner`, `.expiry`, `.disable` or
    `.enable`.

    Args:
        device_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateVpnDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VpnDevice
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
    body: UpdateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | VpnDevice]:
    """Rename, re-own, re-date, disable or enable a device

     Org admin (a key needs `gateways:write` and `org:admin`). A field left
    out is left alone; `expiresAt` null is never. A disabled device keeps
    its address and key and is dropped by the hub until enabled.
    Audited as `vpn.device.rename`, `.owner`, `.expiry`, `.disable` or
    `.enable`.

    Args:
        device_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateVpnDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VpnDevice]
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
    body: UpdateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | VpnDevice | None:
    """Rename, re-own, re-date, disable or enable a device

     Org admin (a key needs `gateways:write` and `org:admin`). A field left
    out is left alone; `expiresAt` null is never. A disabled device keeps
    its address and key and is dropped by the hub until enabled.
    Audited as `vpn.device.rename`, `.owner`, `.expiry`, `.disable` or
    `.enable`.

    Args:
        device_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateVpnDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VpnDevice
    """

    return (
        await asyncio_detailed(
            device_id=device_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
