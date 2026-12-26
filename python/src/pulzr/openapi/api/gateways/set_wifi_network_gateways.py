from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.set_wifi_network_gateways_request import SetWifiNetworkGatewaysRequest
from ...models.set_wifi_network_gateways_response_200 import (
    SetWifiNetworkGatewaysResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    network_id: UUID,
    *,
    body: SetWifiNetworkGatewaysRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/wifi-networks/{network_id}/gateways".format(
            network_id=quote(str(network_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SetWifiNetworkGatewaysResponse200 | None:
    if response.status_code == 200:
        response_200 = SetWifiNetworkGatewaysResponse200.from_dict(response.json())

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
) -> Response[Error | SetWifiNetworkGatewaysResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetWifiNetworkGatewaysRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SetWifiNetworkGatewaysResponse200]:
    """Set which gateways may use a Wi-Fi network

     Org admin (a key needs org:admin too). The grants as a whole: every
    gateway, or the ones listed. Each grant and revocation is audited and
    the gateways concerned are told to fetch their list.

    Args:
        network_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (SetWifiNetworkGatewaysRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetWifiNetworkGatewaysResponse200]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetWifiNetworkGatewaysRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | SetWifiNetworkGatewaysResponse200 | None:
    """Set which gateways may use a Wi-Fi network

     Org admin (a key needs org:admin too). The grants as a whole: every
    gateway, or the ones listed. Each grant and revocation is audited and
    the gateways concerned are told to fetch their list.

    Args:
        network_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (SetWifiNetworkGatewaysRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetWifiNetworkGatewaysResponse200
    """

    return sync_detailed(
        network_id=network_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    network_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetWifiNetworkGatewaysRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SetWifiNetworkGatewaysResponse200]:
    """Set which gateways may use a Wi-Fi network

     Org admin (a key needs org:admin too). The grants as a whole: every
    gateway, or the ones listed. Each grant and revocation is audited and
    the gateways concerned are told to fetch their list.

    Args:
        network_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (SetWifiNetworkGatewaysRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetWifiNetworkGatewaysResponse200]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetWifiNetworkGatewaysRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | SetWifiNetworkGatewaysResponse200 | None:
    """Set which gateways may use a Wi-Fi network

     Org admin (a key needs org:admin too). The grants as a whole: every
    gateway, or the ones listed. Each grant and revocation is audited and
    the gateways concerned are told to fetch their list.

    Args:
        network_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (SetWifiNetworkGatewaysRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetWifiNetworkGatewaysResponse200
    """

    return (
        await asyncio_detailed(
            network_id=network_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
