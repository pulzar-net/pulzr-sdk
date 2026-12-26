from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_wifi_network_request import AddWifiNetworkRequest
from ...models.add_wifi_network_response_201 import AddWifiNetworkResponse201
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: AddWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/wifi-networks",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AddWifiNetworkResponse201 | Error | QuotaError | None:
    if response.status_code == 201:
        response_201 = AddWifiNetworkResponse201.from_dict(response.json())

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
) -> Response[AddWifiNetworkResponse201 | Error | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AddWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AddWifiNetworkResponse201 | Error | QuotaError]:
    """Add a Wi-Fi network for the organization's gateways

     Org admin (a key needs org:admin too). The key or password is sealed
    at once and given only to a gateway granted the network, which fetches
    it with its own claim secret; it is never answered back. Granted
    gateways are told to fetch their list. Audited, without the secret.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AddWifiNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddWifiNetworkResponse201 | Error | QuotaError]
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
    body: AddWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> AddWifiNetworkResponse201 | Error | QuotaError | None:
    """Add a Wi-Fi network for the organization's gateways

     Org admin (a key needs org:admin too). The key or password is sealed
    at once and given only to a gateway granted the network, which fetches
    it with its own claim secret; it is never answered back. Granted
    gateways are told to fetch their list. Audited, without the secret.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AddWifiNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddWifiNetworkResponse201 | Error | QuotaError
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AddWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AddWifiNetworkResponse201 | Error | QuotaError]:
    """Add a Wi-Fi network for the organization's gateways

     Org admin (a key needs org:admin too). The key or password is sealed
    at once and given only to a gateway granted the network, which fetches
    it with its own claim secret; it is never answered back. Granted
    gateways are told to fetch their list. Audited, without the secret.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AddWifiNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddWifiNetworkResponse201 | Error | QuotaError]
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
    body: AddWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> AddWifiNetworkResponse201 | Error | QuotaError | None:
    """Add a Wi-Fi network for the organization's gateways

     Org admin (a key needs org:admin too). The key or password is sealed
    at once and given only to a gateway granted the network, which fetches
    it with its own claim secret; it is never answered back. Granted
    gateways are told to fetch their list. Audited, without the secret.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AddWifiNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddWifiNetworkResponse201 | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
