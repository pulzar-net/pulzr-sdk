from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_lan_clients_to_add_response import ListLanClientsToAddResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/adapter-devices/lan-clients",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListLanClientsToAddResponse | None:
    if response.status_code == 200:
        response_200 = ListLanClientsToAddResponse.from_dict(response.json())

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
) -> Response[Error | ListLanClientsToAddResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListLanClientsToAddResponse]:
    """LAN clients a LAN-enrolled type can be added as

     For a type whose package says `enroll: lan` (device.json): each client on the organization's
    gateways' LANs heard from in the last hour, or with a learned address, that is none of its devices
    yet. Add one with `POST /api/v1/adapter-devices`, `deviceKey` `ext:lan.<mac without colons>`, its
    `gateway` and `address`. Org admins.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListLanClientsToAddResponse]
    """

    kwargs = _get_kwargs(
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListLanClientsToAddResponse | None:
    """LAN clients a LAN-enrolled type can be added as

     For a type whose package says `enroll: lan` (device.json): each client on the organization's
    gateways' LANs heard from in the last hour, or with a learned address, that is none of its devices
    yet. Add one with `POST /api/v1/adapter-devices`, `deviceKey` `ext:lan.<mac without colons>`, its
    `gateway` and `address`. Org admins.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListLanClientsToAddResponse
    """

    return sync_detailed(
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListLanClientsToAddResponse]:
    """LAN clients a LAN-enrolled type can be added as

     For a type whose package says `enroll: lan` (device.json): each client on the organization's
    gateways' LANs heard from in the last hour, or with a learned address, that is none of its devices
    yet. Add one with `POST /api/v1/adapter-devices`, `deviceKey` `ext:lan.<mac without colons>`, its
    `gateway` and `address`. Org admins.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListLanClientsToAddResponse]
    """

    kwargs = _get_kwargs(
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListLanClientsToAddResponse | None:
    """LAN clients a LAN-enrolled type can be added as

     For a type whose package says `enroll: lan` (device.json): each client on the organization's
    gateways' LANs heard from in the last hour, or with a learned address, that is none of its devices
    yet. Add one with `POST /api/v1/adapter-devices`, `deviceKey` `ext:lan.<mac without colons>`, its
    `gateway` and `address`. Org admins.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListLanClientsToAddResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
