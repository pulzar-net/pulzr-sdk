from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_all_devices_response import ListAllDevicesResponse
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
        "url": "/api/v1/devices",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListAllDevicesResponse | None:
    if response.status_code == 200:
        response_200 = ListAllDevicesResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListAllDevicesResponse]:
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
) -> Response[Error | ListAllDevicesResponse]:
    """Every device, one row each, with how it is doing

     LoRaWAN devices, Bluetooth beacons, IP devices and simulated devices
    together, each with its last report, whether it is online, the gateway
    it is reached through, and `orgAlias` and `orgName` saying whose it is.
    A person of an org that manages sub-orgs also gets theirs, held to the
    applications they see inside each one. A sub-org's device is changed
    from inside it (`X-Active-Org`). `fairUse` is set on LoRaWAN rows,
    with today's share of the allowance, where the org has a fair-use
    policy and the caller may read its airtime (whole-org, and for a key
    `data:read`). A key gets its own org's, narrowed to its applications.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAllDevicesResponse]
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
) -> Error | ListAllDevicesResponse | None:
    """Every device, one row each, with how it is doing

     LoRaWAN devices, Bluetooth beacons, IP devices and simulated devices
    together, each with its last report, whether it is online, the gateway
    it is reached through, and `orgAlias` and `orgName` saying whose it is.
    A person of an org that manages sub-orgs also gets theirs, held to the
    applications they see inside each one. A sub-org's device is changed
    from inside it (`X-Active-Org`). `fairUse` is set on LoRaWAN rows,
    with today's share of the allowance, where the org has a fair-use
    policy and the caller may read its airtime (whole-org, and for a key
    `data:read`). A key gets its own org's, narrowed to its applications.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAllDevicesResponse
    """

    return sync_detailed(
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListAllDevicesResponse]:
    """Every device, one row each, with how it is doing

     LoRaWAN devices, Bluetooth beacons, IP devices and simulated devices
    together, each with its last report, whether it is online, the gateway
    it is reached through, and `orgAlias` and `orgName` saying whose it is.
    A person of an org that manages sub-orgs also gets theirs, held to the
    applications they see inside each one. A sub-org's device is changed
    from inside it (`X-Active-Org`). `fairUse` is set on LoRaWAN rows,
    with today's share of the allowance, where the org has a fair-use
    policy and the caller may read its airtime (whole-org, and for a key
    `data:read`). A key gets its own org's, narrowed to its applications.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAllDevicesResponse]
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
) -> Error | ListAllDevicesResponse | None:
    """Every device, one row each, with how it is doing

     LoRaWAN devices, Bluetooth beacons, IP devices and simulated devices
    together, each with its last report, whether it is online, the gateway
    it is reached through, and `orgAlias` and `orgName` saying whose it is.
    A person of an org that manages sub-orgs also gets theirs, held to the
    applications they see inside each one. A sub-org's device is changed
    from inside it (`X-Active-Org`). `fairUse` is set on LoRaWAN rows,
    with today's share of the allowance, where the org has a fair-use
    policy and the caller may read its airtime (whole-org, and for a key
    `data:read`). A key gets its own org's, narrowed to its applications.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAllDevicesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
