from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_vpn_device_request import CreateVpnDeviceRequest
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.vpn_device_made import VpnDeviceMade
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/vpn/devices",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | VpnDeviceMade | None:
    if response.status_code == 201:
        response_201 = VpnDeviceMade.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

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
    *,
    client: AuthenticatedClient | Client,
    body: CreateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | VpnDeviceMade]:
    """Join a device to the org's network

     Org admin (a key needs `gateways:write` and `org:admin`). Send the
    `publicKey` the device made (`wg genkey | wg pubkey`) and its private
    key never leaves it. Leave `publicKey` out and a keypair is made here:
    `privateKey` and a complete `config` come back in this response only,
    and the private key is not kept. The device reaches the org's
    gateways on its hub and nothing else. Audited as `vpn.device.create`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateVpnDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | VpnDeviceMade]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | VpnDeviceMade | None:
    """Join a device to the org's network

     Org admin (a key needs `gateways:write` and `org:admin`). Send the
    `publicKey` the device made (`wg genkey | wg pubkey`) and its private
    key never leaves it. Leave `publicKey` out and a keypair is made here:
    `privateKey` and a complete `config` come back in this response only,
    and the private key is not kept. The device reaches the org's
    gateways on its hub and nothing else. Audited as `vpn.device.create`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateVpnDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | VpnDeviceMade
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | VpnDeviceMade]:
    """Join a device to the org's network

     Org admin (a key needs `gateways:write` and `org:admin`). Send the
    `publicKey` the device made (`wg genkey | wg pubkey`) and its private
    key never leaves it. Leave `publicKey` out and a keypair is made here:
    `privateKey` and a complete `config` come back in this response only,
    and the private key is not kept. The device reaches the org's
    gateways on its hub and nothing else. Audited as `vpn.device.create`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateVpnDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | VpnDeviceMade]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateVpnDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | VpnDeviceMade | None:
    """Join a device to the org's network

     Org admin (a key needs `gateways:write` and `org:admin`). Send the
    `publicKey` the device made (`wg genkey | wg pubkey`) and its private
    key never leaves it. Leave `publicKey` out and a keypair is made here:
    `privateKey` and a complete `config` come back in this response only,
    and the private key is not kept. The device reaches the org's
    gateways on its hub and nothing else. Audited as `vpn.device.create`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateVpnDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | VpnDeviceMade
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
