from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.update_wifi_network_request import UpdateWifiNetworkRequest
from ...models.update_wifi_network_response_200 import UpdateWifiNetworkResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    network_id: UUID,
    *,
    body: UpdateWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/wifi-networks/{network_id}".format(
            network_id=quote(str(network_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | UpdateWifiNetworkResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateWifiNetworkResponse200.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | QuotaError | UpdateWifiNetworkResponse200]:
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
    body: UpdateWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | UpdateWifiNetworkResponse200]:
    """Change a Wi-Fi network, or replace or clear its key

     Org admin (a key needs org:admin too). Only the fields given change.
    `key` as a string replaces it and null clears it; a network with no
    key is given to no gateway until it has one. An accessory's own
    network takes only `key` and `hidden`. Audited, without the secret.

    Args:
        network_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateWifiNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | UpdateWifiNetworkResponse200]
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
    body: UpdateWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | UpdateWifiNetworkResponse200 | None:
    """Change a Wi-Fi network, or replace or clear its key

     Org admin (a key needs org:admin too). Only the fields given change.
    `key` as a string replaces it and null clears it; a network with no
    key is given to no gateway until it has one. An accessory's own
    network takes only `key` and `hidden`. Audited, without the secret.

    Args:
        network_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateWifiNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | UpdateWifiNetworkResponse200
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
    body: UpdateWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | UpdateWifiNetworkResponse200]:
    """Change a Wi-Fi network, or replace or clear its key

     Org admin (a key needs org:admin too). Only the fields given change.
    `key` as a string replaces it and null clears it; a network with no
    key is given to no gateway until it has one. An accessory's own
    network takes only `key` and `hidden`. Audited, without the secret.

    Args:
        network_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateWifiNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | UpdateWifiNetworkResponse200]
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
    body: UpdateWifiNetworkRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | UpdateWifiNetworkResponse200 | None:
    """Change a Wi-Fi network, or replace or clear its key

     Org admin (a key needs org:admin too). Only the fields given change.
    `key` as a string replaces it and null clears it; a network with no
    key is given to no gateway until it has one. An accessory's own
    network takes only `key` and `hidden`. Audited, without the secret.

    Args:
        network_id (UUID):
        x_active_org (str | Unset):  Example: usc.
        body (UpdateWifiNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | UpdateWifiNetworkResponse200
    """

    return (
        await asyncio_detailed(
            network_id=network_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
