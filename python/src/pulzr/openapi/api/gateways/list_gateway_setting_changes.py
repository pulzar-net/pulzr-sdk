from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_gateway_setting_changes_response import (
    ListGatewaySettingChangesResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    *,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gateway-ops/{gateway_id}/settings/changes".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListGatewaySettingChangesResponse | None:
    if response.status_code == 200:
        response_200 = ListGatewaySettingChangesResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | ListGatewaySettingChangesResponse]:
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
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListGatewaySettingChangesResponse]:
    """Changes made to a gateway's settings

     The newest first, with their outcome. Never contacts the gateway.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGatewaySettingChangesResponse]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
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
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Error | ListGatewaySettingChangesResponse | None:
    """Changes made to a gateway's settings

     The newest first, with their outcome. Never contacts the gateway.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGatewaySettingChangesResponse
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
        limit=limit,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListGatewaySettingChangesResponse]:
    """Changes made to a gateway's settings

     The newest first, with their outcome. Never contacts the gateway.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGatewaySettingChangesResponse]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Error | ListGatewaySettingChangesResponse | None:
    """Changes made to a gateway's settings

     The newest first, with their outcome. Never contacts the gateway.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGatewaySettingChangesResponse
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            limit=limit,
            x_active_org=x_active_org,
        )
    ).parsed
