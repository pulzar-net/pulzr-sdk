from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.bus_retention import BusRetention
from ...models.error import Error
from ...models.put_bus_retention_request import PutBusRetentionRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PutBusRetentionRequest,
    gateway: str | Unset = UNSET,
    ip_device: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["gateway"] = gateway

    params["ipDevice"] = ip_device

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/adapter-devices/retention",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BusRetention | Error | None:
    if response.status_code == 200:
        response_200 = BusRetention.from_dict(response.json())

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
) -> Response[BusRetention | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PutBusRetentionRequest,
    gateway: str | Unset = UNSET,
    ip_device: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[BusRetention | Error]:
    """Set the retention units behind an adapter take

     Org admins. Every unit behind the gateway or IP device without a retention of its own keeps its
    stored data this long; older data is deleted daily. Null: the organization's retention.

    Args:
        gateway (str | Unset):
        ip_device (str | Unset):
        x_active_org (str | Unset):  Example: usc.
        body (PutBusRetentionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusRetention | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        gateway=gateway,
        ip_device=ip_device,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PutBusRetentionRequest,
    gateway: str | Unset = UNSET,
    ip_device: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> BusRetention | Error | None:
    """Set the retention units behind an adapter take

     Org admins. Every unit behind the gateway or IP device without a retention of its own keeps its
    stored data this long; older data is deleted daily. Null: the organization's retention.

    Args:
        gateway (str | Unset):
        ip_device (str | Unset):
        x_active_org (str | Unset):  Example: usc.
        body (PutBusRetentionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusRetention | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        gateway=gateway,
        ip_device=ip_device,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PutBusRetentionRequest,
    gateway: str | Unset = UNSET,
    ip_device: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[BusRetention | Error]:
    """Set the retention units behind an adapter take

     Org admins. Every unit behind the gateway or IP device without a retention of its own keeps its
    stored data this long; older data is deleted daily. Null: the organization's retention.

    Args:
        gateway (str | Unset):
        ip_device (str | Unset):
        x_active_org (str | Unset):  Example: usc.
        body (PutBusRetentionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusRetention | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        gateway=gateway,
        ip_device=ip_device,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PutBusRetentionRequest,
    gateway: str | Unset = UNSET,
    ip_device: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> BusRetention | Error | None:
    """Set the retention units behind an adapter take

     Org admins. Every unit behind the gateway or IP device without a retention of its own keeps its
    stored data this long; older data is deleted daily. Null: the organization's retention.

    Args:
        gateway (str | Unset):
        ip_device (str | Unset):
        x_active_org (str | Unset):  Example: usc.
        body (PutBusRetentionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusRetention | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            gateway=gateway,
            ip_device=ip_device,
            x_active_org=x_active_org,
        )
    ).parsed
