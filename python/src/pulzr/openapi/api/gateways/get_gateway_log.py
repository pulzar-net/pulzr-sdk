import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.gateway_log_page import GatewayLogPage
from ...models.get_gateway_log_level import (
    GetGatewayLogLevel,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    *,
    source: str | Unset = UNSET,
    level: GetGatewayLogLevel | Unset = UNSET,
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
        "url": "/api/v1/gateway-ops/{gateway_id}/log".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    source: str | Unset = UNSET,
    level: GetGatewayLogLevel | Unset = UNSET,
    q: str | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = 200,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GatewayLogPage]:
    """The gateway's log

     One stream of what happened to the gateway and what it said: firmware
    updates and their errors, commands run on it, outages, tunnel and
    uplink changes, settings changes, and the lines its PulzrOS forwards
    from its own system log. Stored, so reading it never contacts the
    gateway. Kept 90 days; lines written while another organization owned
    the gateway are left out.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        source (str | Unset):
        level (GetGatewayLogLevel | Unset):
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
        gateway_id=gateway_id,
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
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    source: str | Unset = UNSET,
    level: GetGatewayLogLevel | Unset = UNSET,
    q: str | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = 200,
    x_active_org: str | Unset = UNSET,
) -> Error | GatewayLogPage | None:
    """The gateway's log

     One stream of what happened to the gateway and what it said: firmware
    updates and their errors, commands run on it, outages, tunnel and
    uplink changes, settings changes, and the lines its PulzrOS forwards
    from its own system log. Stored, so reading it never contacts the
    gateway. Kept 90 days; lines written while another organization owned
    the gateway are left out.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        source (str | Unset):
        level (GetGatewayLogLevel | Unset):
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
        gateway_id=gateway_id,
        client=client,
        source=source,
        level=level,
        q=q,
        since=since,
        before=before,
        limit=limit,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    source: str | Unset = UNSET,
    level: GetGatewayLogLevel | Unset = UNSET,
    q: str | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = 200,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GatewayLogPage]:
    """The gateway's log

     One stream of what happened to the gateway and what it said: firmware
    updates and their errors, commands run on it, outages, tunnel and
    uplink changes, settings changes, and the lines its PulzrOS forwards
    from its own system log. Stored, so reading it never contacts the
    gateway. Kept 90 days; lines written while another organization owned
    the gateway are left out.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        source (str | Unset):
        level (GetGatewayLogLevel | Unset):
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
        gateway_id=gateway_id,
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
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    source: str | Unset = UNSET,
    level: GetGatewayLogLevel | Unset = UNSET,
    q: str | Unset = UNSET,
    since: datetime.datetime | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = 200,
    x_active_org: str | Unset = UNSET,
) -> Error | GatewayLogPage | None:
    """The gateway's log

     One stream of what happened to the gateway and what it said: firmware
    updates and their errors, commands run on it, outages, tunnel and
    uplink changes, settings changes, and the lines its PulzrOS forwards
    from its own system log. Stored, so reading it never contacts the
    gateway. Kept 90 days; lines written while another organization owned
    the gateway are left out.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        source (str | Unset):
        level (GetGatewayLogLevel | Unset):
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
            gateway_id=gateway_id,
            client=client,
            source=source,
            level=level,
            q=q,
            since=since,
            before=before,
            limit=limit,
            x_active_org=x_active_org,
        )
    ).parsed
