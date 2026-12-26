from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_gateway_status_response_200 import GetGatewayStatusResponse200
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
        "method": "get",
        "url": "/api/v1/gateway-ops/{gateway_id}/status".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetGatewayStatusResponse200 | None:
    if response.status_code == 200:
        response_200 = GetGatewayStatusResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GetGatewayStatusResponse200]:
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
) -> Response[Error | GetGatewayStatusResponse200]:
    """Ask the gateway how it is, over its management link

     Runs the model's status command on the gateway itself (uptime, the
    packet forwarder, the concentrator), so it needs a management address
    and costs a little data on a cellular gateway. The cheap reads are the
    gateway list and `/backhaul`, which never touch the device.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetGatewayStatusResponse200]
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
) -> Error | GetGatewayStatusResponse200 | None:
    """Ask the gateway how it is, over its management link

     Runs the model's status command on the gateway itself (uptime, the
    packet forwarder, the concentrator), so it needs a management address
    and costs a little data on a cellular gateway. The cheap reads are the
    gateway list and `/backhaul`, which never touch the device.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetGatewayStatusResponse200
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
) -> Response[Error | GetGatewayStatusResponse200]:
    """Ask the gateway how it is, over its management link

     Runs the model's status command on the gateway itself (uptime, the
    packet forwarder, the concentrator), so it needs a management address
    and costs a little data on a cellular gateway. The cheap reads are the
    gateway list and `/backhaul`, which never touch the device.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetGatewayStatusResponse200]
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
) -> Error | GetGatewayStatusResponse200 | None:
    """Ask the gateway how it is, over its management link

     Runs the model's status command on the gateway itself (uptime, the
    packet forwarder, the concentrator), so it needs a management address
    and costs a little data on a cellular gateway. The cheap reads are the
    gateway list and `/backhaul`, which never touch the device.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetGatewayStatusResponse200
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
