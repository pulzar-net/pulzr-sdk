from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.gateway_mcp_tools import GatewayMcpTools
from ...types import Response


def _get_kwargs(
    gateway_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gateway-ops/{gateway_id}/mcp/tools".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | GatewayMcpTools | None:
    if response.status_code == 200:
        response_200 = GatewayMcpTools.from_dict(response.json())

        return response_200

    if response.status_code == 501:
        response_501 = cast(Any, None)
        return response_501

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | GatewayMcpTools]:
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
) -> Response[Any | GatewayMcpTools]:
    """A PulzrOS gateway's MCP tools

     The tools the gateway's own MCP server offers the caller, asked of it through its management link
    (SIM data when that is its only path). Every console route the caller may use, the device tools
    (requests to LAN devices, their pages and ports) and packet captures.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GatewayMcpTools]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | GatewayMcpTools | None:
    """A PulzrOS gateway's MCP tools

     The tools the gateway's own MCP server offers the caller, asked of it through its management link
    (SIM data when that is its only path). Every console route the caller may use, the device tools
    (requests to LAN devices, their pages and ports) and packet captures.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GatewayMcpTools
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | GatewayMcpTools]:
    """A PulzrOS gateway's MCP tools

     The tools the gateway's own MCP server offers the caller, asked of it through its management link
    (SIM data when that is its only path). Every console route the caller may use, the device tools
    (requests to LAN devices, their pages and ports) and packet captures.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GatewayMcpTools]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | GatewayMcpTools | None:
    """A PulzrOS gateway's MCP tools

     The tools the gateway's own MCP server offers the caller, asked of it through its management link
    (SIM data when that is its only path). Every console route the caller may use, the device tools
    (requests to LAN devices, their pages and ports) and packet captures.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GatewayMcpTools
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
        )
    ).parsed
