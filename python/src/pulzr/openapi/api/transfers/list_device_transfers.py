from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_device_transfers_direction import (
    ListDeviceTransfersDirection,
)
from ...models.list_device_transfers_response import ListDeviceTransfersResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    direction: ListDeviceTransfersDirection | Unset = UNSET,
    status: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction

    params["direction"] = json_direction

    params["status"] = status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/device-transfers",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListDeviceTransfersResponse | None:
    if response.status_code == 200:
        response_200 = ListDeviceTransfersResponse.from_dict(response.json())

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
) -> Response[Error | ListDeviceTransfersResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    direction: ListDeviceTransfersDirection | Unset = UNSET,
    status: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListDeviceTransfersResponse]:
    """Transfer offers to and from this organization

    Args:
        direction (ListDeviceTransfersDirection | Unset):
        status (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDeviceTransfersResponse]
    """

    kwargs = _get_kwargs(
        direction=direction,
        status=status,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    direction: ListDeviceTransfersDirection | Unset = UNSET,
    status: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListDeviceTransfersResponse | None:
    """Transfer offers to and from this organization

    Args:
        direction (ListDeviceTransfersDirection | Unset):
        status (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDeviceTransfersResponse
    """

    return sync_detailed(
        client=client,
        direction=direction,
        status=status,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    direction: ListDeviceTransfersDirection | Unset = UNSET,
    status: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListDeviceTransfersResponse]:
    """Transfer offers to and from this organization

    Args:
        direction (ListDeviceTransfersDirection | Unset):
        status (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDeviceTransfersResponse]
    """

    kwargs = _get_kwargs(
        direction=direction,
        status=status,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    direction: ListDeviceTransfersDirection | Unset = UNSET,
    status: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | ListDeviceTransfersResponse | None:
    """Transfer offers to and from this organization

    Args:
        direction (ListDeviceTransfersDirection | Unset):
        status (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDeviceTransfersResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            direction=direction,
            status=status,
            x_active_org=x_active_org,
        )
    ).parsed
