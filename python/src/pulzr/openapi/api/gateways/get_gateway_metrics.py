from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.gateway_metrics import GatewayMetrics
from ...models.get_gateway_metrics_aggregation import (
    GetGatewayMetricsAggregation,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    *,
    hours: int | Unset = 24,
    aggregation: GetGatewayMetricsAggregation | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["hours"] = hours

    json_aggregation: str | Unset = UNSET
    if not isinstance(aggregation, Unset):
        json_aggregation = aggregation

    params["aggregation"] = json_aggregation

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gateways/{gateway_id}/metrics".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GatewayMetrics | None:
    if response.status_code == 200:
        response_200 = GatewayMetrics.from_dict(response.json())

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
) -> Response[Error | GatewayMetrics]:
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
    hours: int | Unset = 24,
    aggregation: GetGatewayMetricsAggregation | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GatewayMetrics]:
    """A gateway's traffic, from the LNS

     Packets received and sent, by frequency, data rate and status, in
    buckets ending now. The LNS's own response, passed through; an LNS
    error keeps its status, with the LNS's own error under `lns`.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        hours (int | Unset):  Default: 24.
        aggregation (GetGatewayMetricsAggregation | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GatewayMetrics]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        hours=hours,
        aggregation=aggregation,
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
    hours: int | Unset = 24,
    aggregation: GetGatewayMetricsAggregation | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GatewayMetrics | None:
    """A gateway's traffic, from the LNS

     Packets received and sent, by frequency, data rate and status, in
    buckets ending now. The LNS's own response, passed through; an LNS
    error keeps its status, with the LNS's own error under `lns`.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        hours (int | Unset):  Default: 24.
        aggregation (GetGatewayMetricsAggregation | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GatewayMetrics
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
        hours=hours,
        aggregation=aggregation,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    hours: int | Unset = 24,
    aggregation: GetGatewayMetricsAggregation | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GatewayMetrics]:
    """A gateway's traffic, from the LNS

     Packets received and sent, by frequency, data rate and status, in
    buckets ending now. The LNS's own response, passed through; an LNS
    error keeps its status, with the LNS's own error under `lns`.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        hours (int | Unset):  Default: 24.
        aggregation (GetGatewayMetricsAggregation | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GatewayMetrics]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        hours=hours,
        aggregation=aggregation,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    hours: int | Unset = 24,
    aggregation: GetGatewayMetricsAggregation | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GatewayMetrics | None:
    """A gateway's traffic, from the LNS

     Packets received and sent, by frequency, data rate and status, in
    buckets ending now. The LNS's own response, passed through; an LNS
    error keeps its status, with the LNS's own error under `lns`.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        hours (int | Unset):  Default: 24.
        aggregation (GetGatewayMetricsAggregation | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GatewayMetrics
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            hours=hours,
            aggregation=aggregation,
            x_active_org=x_active_org,
        )
    ).parsed
