from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.call_gateway_mcp_tool_request import CallGatewayMcpToolRequest
from ...models.call_gateway_mcp_tool_response_200 import CallGatewayMcpToolResponse200
from ...types import Response


def _get_kwargs(
    gateway_id: str,
    *,
    body: CallGatewayMcpToolRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/{gateway_id}/mcp/call".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | CallGatewayMcpToolResponse200 | None:
    if response.status_code == 200:
        response_200 = CallGatewayMcpToolResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | CallGatewayMcpToolResponse200]:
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
    body: CallGatewayMcpToolRequest,
) -> Response[Any | CallGatewayMcpToolResponse200]:
    """Call a PulzrOS gateway's MCP tool

     One tool of the gateway's MCP server. A tool the gateway marks read-only needs read access; a change
    needs manage; the root shell needs shell and is never an API key's. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CallGatewayMcpToolRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CallGatewayMcpToolResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CallGatewayMcpToolRequest,
) -> Any | CallGatewayMcpToolResponse200 | None:
    """Call a PulzrOS gateway's MCP tool

     One tool of the gateway's MCP server. A tool the gateway marks read-only needs read access; a change
    needs manage; the root shell needs shell and is never an API key's. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CallGatewayMcpToolRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CallGatewayMcpToolResponse200
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CallGatewayMcpToolRequest,
) -> Response[Any | CallGatewayMcpToolResponse200]:
    """Call a PulzrOS gateway's MCP tool

     One tool of the gateway's MCP server. A tool the gateway marks read-only needs read access; a change
    needs manage; the root shell needs shell and is never an API key's. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CallGatewayMcpToolRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CallGatewayMcpToolResponse200]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CallGatewayMcpToolRequest,
) -> Any | CallGatewayMcpToolResponse200 | None:
    """Call a PulzrOS gateway's MCP tool

     One tool of the gateway's MCP server. A tool the gateway marks read-only needs read access; a change
    needs manage; the root shell needs shell and is never an API key's. Audited.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        body (CallGatewayMcpToolRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CallGatewayMcpToolResponse200
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            body=body,
        )
    ).parsed
