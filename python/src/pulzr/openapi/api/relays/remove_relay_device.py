from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.removed import Removed
from ...types import UNSET, Response, Unset


def _get_kwargs(
    relay_eui: str,
    dev_eui: str,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/relays/{relay_eui}/devices/{dev_eui}".format(
            relay_eui=quote(str(relay_eui), safe=""),
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Removed | None:
    if response.status_code == 200:
        response_200 = Removed.from_dict(response.json())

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
) -> Response[Error | Removed]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    relay_eui: str,
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Removed]:
    """Stop serving a device through a relay

    Args:
        relay_eui (str):  Example: 0016c001ff100001.
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Removed]
    """

    kwargs = _get_kwargs(
        relay_eui=relay_eui,
        dev_eui=dev_eui,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    relay_eui: str,
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | Removed | None:
    """Stop serving a device through a relay

    Args:
        relay_eui (str):  Example: 0016c001ff100001.
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Removed
    """

    return sync_detailed(
        relay_eui=relay_eui,
        dev_eui=dev_eui,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    relay_eui: str,
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | Removed]:
    """Stop serving a device through a relay

    Args:
        relay_eui (str):  Example: 0016c001ff100001.
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Removed]
    """

    kwargs = _get_kwargs(
        relay_eui=relay_eui,
        dev_eui=dev_eui,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    relay_eui: str,
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | Removed | None:
    """Stop serving a device through a relay

    Args:
        relay_eui (str):  Example: 0016c001ff100001.
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Removed
    """

    return (
        await asyncio_detailed(
            relay_eui=relay_eui,
            dev_eui=dev_eui,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
