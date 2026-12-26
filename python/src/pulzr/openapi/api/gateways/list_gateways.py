from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_gateways_response import ListGatewaysResponse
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
        "url": "/api/v1/gateways",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListGatewaysResponse | None:
    if response.status_code == 200:
        response_200 = ListGatewaysResponse.from_dict(response.json())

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
) -> Response[Error | ListGatewaysResponse]:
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
) -> Response[Error | ListGatewaysResponse]:
    """Gateways in the org's tenant

     From the LNS, enriched with what Pulzr Net knows (model, radios,
    firmware), plus the org's Bluetooth-only gateways and Pulzr's
    community ones. Sorted by name. `state` is `ONLINE`, `OFFLINE` or
    `NEVER_SEEN`; `lastSeenAt` says when. Coordinates of 0/0 are null.
    Network staff see every gateway with management fields; that shape is
    not documented here.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGatewaysResponse]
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
) -> Error | ListGatewaysResponse | None:
    """Gateways in the org's tenant

     From the LNS, enriched with what Pulzr Net knows (model, radios,
    firmware), plus the org's Bluetooth-only gateways and Pulzr's
    community ones. Sorted by name. `state` is `ONLINE`, `OFFLINE` or
    `NEVER_SEEN`; `lastSeenAt` says when. Coordinates of 0/0 are null.
    Network staff see every gateway with management fields; that shape is
    not documented here.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGatewaysResponse
    """

    return sync_detailed(
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListGatewaysResponse]:
    """Gateways in the org's tenant

     From the LNS, enriched with what Pulzr Net knows (model, radios,
    firmware), plus the org's Bluetooth-only gateways and Pulzr's
    community ones. Sorted by name. `state` is `ONLINE`, `OFFLINE` or
    `NEVER_SEEN`; `lastSeenAt` says when. Coordinates of 0/0 are null.
    Network staff see every gateway with management fields; that shape is
    not documented here.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListGatewaysResponse]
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
) -> Error | ListGatewaysResponse | None:
    """Gateways in the org's tenant

     From the LNS, enriched with what Pulzr Net knows (model, radios,
    firmware), plus the org's Bluetooth-only gateways and Pulzr's
    community ones. Sorted by name. `state` is `ONLINE`, `OFFLINE` or
    `NEVER_SEEN`; `lastSeenAt` says when. Coordinates of 0/0 are null.
    Network staff see every gateway with management fields; that shape is
    not documented here.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListGatewaysResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
