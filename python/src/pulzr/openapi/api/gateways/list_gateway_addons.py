from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_gateway_addons_response import ListGatewayAddonsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/gateway-ops/{gateway_id}/addons".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListGatewayAddonsResponse | None:
    if response.status_code == 200:
        response_200 = ListGatewayAddonsResponse.from_dict(response.json())

        return response_200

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
) -> Response[Error | ListGatewayAddonsResponse]:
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
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListGatewayAddonsResponse]:
    """The add-ons of this gateway's PulzrOS release, and what the gateway reports of them

     Each add-on of the release the gateway runs, for its board (file size for its architecture), whether
    its image has it built in, whether a lock refuses it, and what the gateway last reported of it, with
    the latest job. Never contacts the gateway. `lock.reason` is shown to Pulzr staff only.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGatewayAddonsResponse]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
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
    x_active_org: str | Unset = UNSET,
) -> Error | ListGatewayAddonsResponse | None:
    """The add-ons of this gateway's PulzrOS release, and what the gateway reports of them

     Each add-on of the release the gateway runs, for its board (file size for its architecture), whether
    its image has it built in, whether a lock refuses it, and what the gateway last reported of it, with
    the latest job. Never contacts the gateway. `lock.reason` is shown to Pulzr staff only.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGatewayAddonsResponse
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListGatewayAddonsResponse]:
    """The add-ons of this gateway's PulzrOS release, and what the gateway reports of them

     Each add-on of the release the gateway runs, for its board (file size for its architecture), whether
    its image has it built in, whether a lock refuses it, and what the gateway last reported of it, with
    the latest job. Never contacts the gateway. `lock.reason` is shown to Pulzr staff only.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGatewayAddonsResponse]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListGatewayAddonsResponse | None:
    """The add-ons of this gateway's PulzrOS release, and what the gateway reports of them

     Each add-on of the release the gateway runs, for its board (file size for its architecture), whether
    its image has it built in, whether a lock refuses it, and what the gateway last reported of it, with
    the latest job. Never contacts the gateway. `lock.reason` is shown to Pulzr staff only.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGatewayAddonsResponse
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
