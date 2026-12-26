from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.rotate_gateway_broker_password_response import (
    RotateGatewayBrokerPasswordResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/{gateway_id}/broker-password/rotate".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | RotateGatewayBrokerPasswordResponse | None:
    if response.status_code == 200:
        response_200 = RotateGatewayBrokerPasswordResponse.from_dict(response.json())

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
) -> Response[Error | RotateGatewayBrokerPasswordResponse]:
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
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RotateGatewayBrokerPasswordResponse]:
    """Rotate the gateway's broker password

     Org admin of the owner (a key needs `gateways:write` and `org:admin`).
    The gateway is asked over the broker to fetch it now (PulzrOS 0.7.7 or
    later, while online; `fetching`), else hears it on its next report. It
    fetches a new password over HTTPS with its own claim secret and
    confirms once it connects on it.
    The old password stops working, and its sessions close, as the new
    one is issued; a gateway that misses the answer fetches another on
    its next report. PulzrOS 0.7.6 or later; nothing changes on older
    firmware. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateGatewayBrokerPasswordResponse]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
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
    x_active_org: str | Unset = UNSET,
) -> Error | RotateGatewayBrokerPasswordResponse | None:
    """Rotate the gateway's broker password

     Org admin of the owner (a key needs `gateways:write` and `org:admin`).
    The gateway is asked over the broker to fetch it now (PulzrOS 0.7.7 or
    later, while online; `fetching`), else hears it on its next report. It
    fetches a new password over HTTPS with its own claim secret and
    confirms once it connects on it.
    The old password stops working, and its sessions close, as the new
    one is issued; a gateway that misses the answer fetches another on
    its next report. PulzrOS 0.7.6 or later; nothing changes on older
    firmware. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateGatewayBrokerPasswordResponse
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | RotateGatewayBrokerPasswordResponse]:
    """Rotate the gateway's broker password

     Org admin of the owner (a key needs `gateways:write` and `org:admin`).
    The gateway is asked over the broker to fetch it now (PulzrOS 0.7.7 or
    later, while online; `fetching`), else hears it on its next report. It
    fetches a new password over HTTPS with its own claim secret and
    confirms once it connects on it.
    The old password stops working, and its sessions close, as the new
    one is issued; a gateway that misses the answer fetches another on
    its next report. PulzrOS 0.7.6 or later; nothing changes on older
    firmware. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateGatewayBrokerPasswordResponse]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | RotateGatewayBrokerPasswordResponse | None:
    """Rotate the gateway's broker password

     Org admin of the owner (a key needs `gateways:write` and `org:admin`).
    The gateway is asked over the broker to fetch it now (PulzrOS 0.7.7 or
    later, while online; `fetching`), else hears it on its next report. It
    fetches a new password over HTTPS with its own claim secret and
    confirms once it connects on it.
    The old password stops working, and its sessions close, as the new
    one is issued; a gateway that misses the answer fetches another on
    its next report. PulzrOS 0.7.6 or later; nothing changes on older
    firmware. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateGatewayBrokerPasswordResponse
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
