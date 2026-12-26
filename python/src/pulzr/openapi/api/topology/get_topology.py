import datetime
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_topology_response import GetTopologyResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    gateway: str | Unset = UNSET,
    device: str | Unset = UNSET,
    bbox: str | Unset = UNSET,
    at: datetime.datetime | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["gateway"] = gateway

    params["device"] = device

    params["bbox"] = bbox

    json_at: str | Unset = UNSET
    if not isinstance(at, Unset):
        json_at = at.isoformat()
    params["at"] = json_at

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/topology",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetTopologyResponse | None:
    if response.status_code == 200:
        response_200 = GetTopologyResponse.from_dict(response.json())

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
) -> Response[Error | GetTopologyResponse]:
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
    device: str | Unset = UNSET,
    bbox: str | Unset = UNSET,
    at: datetime.datetime | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetTopologyResponse]:
    """How the org's devices reach the network

     Edges between device keys (`gw:`, `lorawan:`, `ble:`, `ip:`, `modbus:` ...), pointing from the
    sensor side to the cloud side, with the nodes at their ends. Derived every five minutes from stored
    traffic and configuration; nothing here asks a gateway. Only the org's own edges: a gateway that
    hears several orgs answers each with its own, and a gateway whose word the org may not use is a node
    with no name or position. Give at most one of `gateway`, `device` and `bbox`; with none, every edge
    of the org.

    Args:
        gateway (str | Unset):
        device (str | Unset):
        bbox (str | Unset):
        at (datetime.datetime | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTopologyResponse]
    """

    kwargs = _get_kwargs(
        gateway=gateway,
        device=device,
        bbox=bbox,
        at=at,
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
    device: str | Unset = UNSET,
    bbox: str | Unset = UNSET,
    at: datetime.datetime | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GetTopologyResponse | None:
    """How the org's devices reach the network

     Edges between device keys (`gw:`, `lorawan:`, `ble:`, `ip:`, `modbus:` ...), pointing from the
    sensor side to the cloud side, with the nodes at their ends. Derived every five minutes from stored
    traffic and configuration; nothing here asks a gateway. Only the org's own edges: a gateway that
    hears several orgs answers each with its own, and a gateway whose word the org may not use is a node
    with no name or position. Give at most one of `gateway`, `device` and `bbox`; with none, every edge
    of the org.

    Args:
        gateway (str | Unset):
        device (str | Unset):
        bbox (str | Unset):
        at (datetime.datetime | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTopologyResponse
    """

    return sync_detailed(
        client=client,
        gateway=gateway,
        device=device,
        bbox=bbox,
        at=at,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    gateway: str | Unset = UNSET,
    device: str | Unset = UNSET,
    bbox: str | Unset = UNSET,
    at: datetime.datetime | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetTopologyResponse]:
    """How the org's devices reach the network

     Edges between device keys (`gw:`, `lorawan:`, `ble:`, `ip:`, `modbus:` ...), pointing from the
    sensor side to the cloud side, with the nodes at their ends. Derived every five minutes from stored
    traffic and configuration; nothing here asks a gateway. Only the org's own edges: a gateway that
    hears several orgs answers each with its own, and a gateway whose word the org may not use is a node
    with no name or position. Give at most one of `gateway`, `device` and `bbox`; with none, every edge
    of the org.

    Args:
        gateway (str | Unset):
        device (str | Unset):
        bbox (str | Unset):
        at (datetime.datetime | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetTopologyResponse]
    """

    kwargs = _get_kwargs(
        gateway=gateway,
        device=device,
        bbox=bbox,
        at=at,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    gateway: str | Unset = UNSET,
    device: str | Unset = UNSET,
    bbox: str | Unset = UNSET,
    at: datetime.datetime | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | GetTopologyResponse | None:
    """How the org's devices reach the network

     Edges between device keys (`gw:`, `lorawan:`, `ble:`, `ip:`, `modbus:` ...), pointing from the
    sensor side to the cloud side, with the nodes at their ends. Derived every five minutes from stored
    traffic and configuration; nothing here asks a gateway. Only the org's own edges: a gateway that
    hears several orgs answers each with its own, and a gateway whose word the org may not use is a node
    with no name or position. Give at most one of `gateway`, `device` and `bbox`; with none, every edge
    of the org.

    Args:
        gateway (str | Unset):
        device (str | Unset):
        bbox (str | Unset):
        at (datetime.datetime | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetTopologyResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            gateway=gateway,
            device=device,
            bbox=bbox,
            at=at,
            x_active_org=x_active_org,
        )
    ).parsed
