from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_adapter_discoveries_response import ListAdapterDiscoveriesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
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
        "method": "get",
        "url": "/api/v1/adapter-devices/discoveries",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListAdapterDiscoveriesResponse | None:
    if response.status_code == 200:
        response_200 = ListAdapterDiscoveriesResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | ListAdapterDiscoveriesResponse]:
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
    ip_device: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListAdapterDiscoveriesResponse]:
    """Devices a gateway's adapter found

     Protocol keys the organization's gateways (pulzr-edge, as adapter `edge-<EUI>`) and IP devices
    bridging their own buses (`dev-<EUI>`) report that nobody has added, newest first, with the last
    message each sent. Add one with `POST /api/v1/adapter-devices`.

    Args:
        gateway (str | Unset):
        ip_device (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAdapterDiscoveriesResponse]
    """

    kwargs = _get_kwargs(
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
    gateway: str | Unset = UNSET,
    ip_device: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListAdapterDiscoveriesResponse | None:
    """Devices a gateway's adapter found

     Protocol keys the organization's gateways (pulzr-edge, as adapter `edge-<EUI>`) and IP devices
    bridging their own buses (`dev-<EUI>`) report that nobody has added, newest first, with the last
    message each sent. Add one with `POST /api/v1/adapter-devices`.

    Args:
        gateway (str | Unset):
        ip_device (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAdapterDiscoveriesResponse
    """

    return sync_detailed(
        client=client,
        gateway=gateway,
        ip_device=ip_device,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    gateway: str | Unset = UNSET,
    ip_device: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListAdapterDiscoveriesResponse]:
    """Devices a gateway's adapter found

     Protocol keys the organization's gateways (pulzr-edge, as adapter `edge-<EUI>`) and IP devices
    bridging their own buses (`dev-<EUI>`) report that nobody has added, newest first, with the last
    message each sent. Add one with `POST /api/v1/adapter-devices`.

    Args:
        gateway (str | Unset):
        ip_device (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAdapterDiscoveriesResponse]
    """

    kwargs = _get_kwargs(
        gateway=gateway,
        ip_device=ip_device,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    gateway: str | Unset = UNSET,
    ip_device: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListAdapterDiscoveriesResponse | None:
    """Devices a gateway's adapter found

     Protocol keys the organization's gateways (pulzr-edge, as adapter `edge-<EUI>`) and IP devices
    bridging their own buses (`dev-<EUI>`) report that nobody has added, newest first, with the last
    message each sent. Add one with `POST /api/v1/adapter-devices`.

    Args:
        gateway (str | Unset):
        ip_device (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAdapterDiscoveriesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            gateway=gateway,
            ip_device=ip_device,
            x_active_org=x_active_org,
        )
    ).parsed
