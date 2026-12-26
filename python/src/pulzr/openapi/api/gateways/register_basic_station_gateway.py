from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.register_basic_station_gateway_request import (
    RegisterBasicStationGatewayRequest,
)
from ...models.register_basic_station_gateway_response import (
    RegisterBasicStationGatewayResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RegisterBasicStationGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateways/basic-station",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | RegisterBasicStationGatewayResponse | None:
    if response.status_code == 201:
        response_201 = RegisterBasicStationGatewayResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | QuotaError | RegisterBasicStationGatewayResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RegisterBasicStationGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | RegisterBasicStationGatewayResponse]:
    """Register a LoRa Basics Station gateway

     Adds the gateway to the active organization's LNS tenant and issues
    its CUPS and LNS credentials. The bundle is returned once: only a hash
    or fingerprint is kept, and no endpoint shows it again. Needs an org
    admin (`org:admin` for a key) and an organization allowed to add
    gateways. The gateway gets data-plane credentials only. Network staff
    may name the organization with `orgId`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RegisterBasicStationGatewayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | RegisterBasicStationGatewayResponse]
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
    body: RegisterBasicStationGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | RegisterBasicStationGatewayResponse | None:
    """Register a LoRa Basics Station gateway

     Adds the gateway to the active organization's LNS tenant and issues
    its CUPS and LNS credentials. The bundle is returned once: only a hash
    or fingerprint is kept, and no endpoint shows it again. Needs an org
    admin (`org:admin` for a key) and an organization allowed to add
    gateways. The gateway gets data-plane credentials only. Network staff
    may name the organization with `orgId`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RegisterBasicStationGatewayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | RegisterBasicStationGatewayResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RegisterBasicStationGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | RegisterBasicStationGatewayResponse]:
    """Register a LoRa Basics Station gateway

     Adds the gateway to the active organization's LNS tenant and issues
    its CUPS and LNS credentials. The bundle is returned once: only a hash
    or fingerprint is kept, and no endpoint shows it again. Needs an org
    admin (`org:admin` for a key) and an organization allowed to add
    gateways. The gateway gets data-plane credentials only. Network staff
    may name the organization with `orgId`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RegisterBasicStationGatewayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | RegisterBasicStationGatewayResponse]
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
    body: RegisterBasicStationGatewayRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | RegisterBasicStationGatewayResponse | None:
    """Register a LoRa Basics Station gateway

     Adds the gateway to the active organization's LNS tenant and issues
    its CUPS and LNS credentials. The bundle is returned once: only a hash
    or fingerprint is kept, and no endpoint shows it again. Needs an org
    admin (`org:admin` for a key) and an organization allowed to add
    gateways. The gateway gets data-plane credentials only. Network staff
    may name the organization with `orgId`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (RegisterBasicStationGatewayRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | RegisterBasicStationGatewayResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
