from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.panel_query_request import PanelQueryRequest
from ...models.panel_series import PanelSeries
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PanelQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/data/query",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | PanelSeries | None:
    if response.status_code == 200:
        response_200 = PanelSeries.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | PanelSeries]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PanelQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | PanelSeries]:
    """One decoded field, aggregated into buckets

     A dashboard panel's query, by decoded field name (see
    `/api/v1/readings` to ask by quantity). Only JSON numbers and booleans
    (as 0/1) are counted. `series` is pivoted: one object per bucket, a
    key per series (`value`, or each device name with
    `groupBy: device`). At most 2000 points. Times are `now`,
    `now-<n><s|m|h|d>` or ISO-8601; the default range is the last 24 h,
    trimmed to the org's retention. Reads only; an API key needs
    `data:read`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (PanelQueryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PanelSeries]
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
    body: PanelQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | PanelSeries | None:
    """One decoded field, aggregated into buckets

     A dashboard panel's query, by decoded field name (see
    `/api/v1/readings` to ask by quantity). Only JSON numbers and booleans
    (as 0/1) are counted. `series` is pivoted: one object per bucket, a
    key per series (`value`, or each device name with
    `groupBy: device`). At most 2000 points. Times are `now`,
    `now-<n><s|m|h|d>` or ISO-8601; the default range is the last 24 h,
    trimmed to the org's retention. Reads only; an API key needs
    `data:read`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (PanelQueryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PanelSeries
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PanelQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | PanelSeries]:
    """One decoded field, aggregated into buckets

     A dashboard panel's query, by decoded field name (see
    `/api/v1/readings` to ask by quantity). Only JSON numbers and booleans
    (as 0/1) are counted. `series` is pivoted: one object per bucket, a
    key per series (`value`, or each device name with
    `groupBy: device`). At most 2000 points. Times are `now`,
    `now-<n><s|m|h|d>` or ISO-8601; the default range is the last 24 h,
    trimmed to the org's retention. Reads only; an API key needs
    `data:read`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (PanelQueryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PanelSeries]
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
    body: PanelQueryRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | PanelSeries | None:
    """One decoded field, aggregated into buckets

     A dashboard panel's query, by decoded field name (see
    `/api/v1/readings` to ask by quantity). Only JSON numbers and booleans
    (as 0/1) are counted. `series` is pivoted: one object per bucket, a
    key per series (`value`, or each device name with
    `groupBy: device`). At most 2000 points. Times are `now`,
    `now-<n><s|m|h|d>` or ISO-8601; the default range is the last 24 h,
    trimmed to the org's retention. Reads only; an API key needs
    `data:read`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (PanelQueryRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PanelSeries
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
