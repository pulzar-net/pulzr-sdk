import datetime
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.gateway_log_page import GatewayLogPage
from ...models.list_gateway_logs_level import (
    ListGatewayLogsLevel,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    gateway: str | Unset = UNSET,
    source: str | Unset = UNSET,
    level: ListGatewayLogsLevel | Unset = UNSET,
    q: str | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = 200,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["gateway"] = gateway

    params["source"] = source

    json_level: str | Unset = UNSET
    if not isinstance(level, Unset):
        json_level = level

    params["level"] = json_level

    params["q"] = q

    json_since: str | Unset = UNSET
    if not isinstance(since, Unset):
        json_since = since.isoformat()
    params["since"] = json_since

    params["before"] = before

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gateway-ops/log",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GatewayLogPage | None:
    if response.status_code == 200:
        response_200 = GatewayLogPage.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GatewayLogPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    gateway: str | Unset = UNSET,
    source: str | Unset = UNSET,
    level: ListGatewayLogsLevel | Unset = UNSET,
    q: str | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = 200,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GatewayLogPage]:
    """Every gateway's log in the organization

     The same lines as one gateway's log, across the organization's gateways.

    Args:
        gateway (str | Unset):
        source (str | Unset):
        level (ListGatewayLogsLevel | Unset):
        q (str | Unset):
        since (datetime.datetime | Unset):
        before (str | Unset):
        limit (int | Unset):  Default: 200.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GatewayLogPage]
    """

    kwargs = _get_kwargs(
        gateway=gateway,
        source=source,
        level=level,
        q=q,
        since=since,
        before=before,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    gateway: str | Unset = UNSET,
    source: str | Unset = UNSET,
    level: ListGatewayLogsLevel | Unset = UNSET,
    q: str | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = 200,
    x_active_org: str | Unset = UNSET,
) -> Error | GatewayLogPage | None:
    """Every gateway's log in the organization

     The same lines as one gateway's log, across the organization's gateways.

    Args:
        gateway (str | Unset):
        source (str | Unset):
        level (ListGatewayLogsLevel | Unset):
        q (str | Unset):
        since (datetime.datetime | Unset):
        before (str | Unset):
        limit (int | Unset):  Default: 200.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GatewayLogPage
    """

    return sync_detailed(
        client=client,
        gateway=gateway,
        source=source,
        level=level,
        q=q,
        since=since,
        before=before,
        limit=limit,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    gateway: str | Unset = UNSET,
    source: str | Unset = UNSET,
    level: ListGatewayLogsLevel | Unset = UNSET,
    q: str | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = 200,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GatewayLogPage]:
    """Every gateway's log in the organization

     The same lines as one gateway's log, across the organization's gateways.

    Args:
        gateway (str | Unset):
        source (str | Unset):
        level (ListGatewayLogsLevel | Unset):
        q (str | Unset):
        since (datetime.datetime | Unset):
        before (str | Unset):
        limit (int | Unset):  Default: 200.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GatewayLogPage]
    """

    kwargs = _get_kwargs(
        gateway=gateway,
        source=source,
        level=level,
        q=q,
        since=since,
        before=before,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    gateway: str | Unset = UNSET,
    source: str | Unset = UNSET,
    level: ListGatewayLogsLevel | Unset = UNSET,
    q: str | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = 200,
    x_active_org: str | Unset = UNSET,
) -> Error | GatewayLogPage | None:
    """Every gateway's log in the organization

     The same lines as one gateway's log, across the organization's gateways.

    Args:
        gateway (str | Unset):
        source (str | Unset):
        level (ListGatewayLogsLevel | Unset):
        q (str | Unset):
        since (datetime.datetime | Unset):
        before (str | Unset):
        limit (int | Unset):  Default: 200.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GatewayLogPage
    """

    return (
        await asyncio_detailed(
            client=client,
            gateway=gateway,
            source=source,
            level=level,
            q=q,
            since=since,
            before=before,
            limit=limit,
            x_active_org=x_active_org,
        )
    ).parsed
