from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.beacon_search import BeaconSearch
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.search_for_beacon_request import SearchForBeaconRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    body: SearchForBeaconRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/provisioning/devices/{dev_eui}/search".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BeaconSearch | Error | QuotaError | None:
    if response.status_code == 200:
        response_200 = BeaconSearch.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = BeaconSearch.from_dict(response.json())

        return response_202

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
) -> Response[BeaconSearch | Error | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SearchForBeaconRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[BeaconSearch | Error | QuotaError]:
    """Search for a beacon that has gone quiet

     Org admin or application owner. For `minutes` (1 to 30, default 15) the gateways that heard the
    beacon in the last 30 days report every kind of frame at their most sensitive, on gateway support
    packages that declare `ble.search`; with none heard, every such gateway of the organization. Pressed
    again while open, the same search runs on from now. `minutes` 0 stops it. Changing a gateway's
    settings may restart its application for a few seconds.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SearchForBeaconRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BeaconSearch | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SearchForBeaconRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> BeaconSearch | Error | QuotaError | None:
    """Search for a beacon that has gone quiet

     Org admin or application owner. For `minutes` (1 to 30, default 15) the gateways that heard the
    beacon in the last 30 days report every kind of frame at their most sensitive, on gateway support
    packages that declare `ble.search`; with none heard, every such gateway of the organization. Pressed
    again while open, the same search runs on from now. `minutes` 0 stops it. Changing a gateway's
    settings may restart its application for a few seconds.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SearchForBeaconRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BeaconSearch | Error | QuotaError
    """

    return sync_detailed(
        dev_eui=dev_eui,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SearchForBeaconRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[BeaconSearch | Error | QuotaError]:
    """Search for a beacon that has gone quiet

     Org admin or application owner. For `minutes` (1 to 30, default 15) the gateways that heard the
    beacon in the last 30 days report every kind of frame at their most sensitive, on gateway support
    packages that declare `ble.search`; with none heard, every such gateway of the organization. Pressed
    again while open, the same search runs on from now. `minutes` 0 stops it. Changing a gateway's
    settings may restart its application for a few seconds.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SearchForBeaconRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BeaconSearch | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SearchForBeaconRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> BeaconSearch | Error | QuotaError | None:
    """Search for a beacon that has gone quiet

     Org admin or application owner. For `minutes` (1 to 30, default 15) the gateways that heard the
    beacon in the last 30 days report every kind of frame at their most sensitive, on gateway support
    packages that declare `ble.search`; with none heard, every such gateway of the organization. Pressed
    again while open, the same search runs on from now. `minutes` 0 stops it. Changing a gateway's
    settings may restart its application for a few seconds.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SearchForBeaconRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BeaconSearch | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
