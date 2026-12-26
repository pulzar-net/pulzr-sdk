from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.coverage_collection import CoverageCollection
from ...models.error import Error
from ...models.get_coverage_resolution import (
    GetCoverageResolution,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    gateway_id: str | Unset = UNSET,
    resolution: GetCoverageResolution | Unset = 9,
    bbox: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["gatewayId"] = gateway_id

    json_resolution: int | Unset = UNSET
    if not isinstance(resolution, Unset):
        json_resolution = resolution

    params["resolution"] = json_resolution

    params["bbox"] = bbox

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/coverage",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CoverageCollection | Error | None:
    if response.status_code == 200:
        response_200 = CoverageCollection.from_dict(response.json())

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
) -> Response[CoverageCollection | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    gateway_id: str | Unset = UNSET,
    resolution: GetCoverageResolution | Unset = 9,
    bbox: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[CoverageCollection | Error]:
    """The org's coverage cells, as GeoJSON

     H3 cells where the org's devices were heard, from devices that report their own position and from
    mapper sessions. Without `gatewayId`, each cell carries its best gateway (highest mean RSSI); with
    it, that gateway's signal only.

    Args:
        gateway_id (str | Unset):
        resolution (GetCoverageResolution | Unset):  Default: 9.
        bbox (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CoverageCollection | Error]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        resolution=resolution,
        bbox=bbox,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    gateway_id: str | Unset = UNSET,
    resolution: GetCoverageResolution | Unset = 9,
    bbox: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> CoverageCollection | Error | None:
    """The org's coverage cells, as GeoJSON

     H3 cells where the org's devices were heard, from devices that report their own position and from
    mapper sessions. Without `gatewayId`, each cell carries its best gateway (highest mean RSSI); with
    it, that gateway's signal only.

    Args:
        gateway_id (str | Unset):
        resolution (GetCoverageResolution | Unset):  Default: 9.
        bbox (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CoverageCollection | Error
    """

    return sync_detailed(
        client=client,
        gateway_id=gateway_id,
        resolution=resolution,
        bbox=bbox,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    gateway_id: str | Unset = UNSET,
    resolution: GetCoverageResolution | Unset = 9,
    bbox: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[CoverageCollection | Error]:
    """The org's coverage cells, as GeoJSON

     H3 cells where the org's devices were heard, from devices that report their own position and from
    mapper sessions. Without `gatewayId`, each cell carries its best gateway (highest mean RSSI); with
    it, that gateway's signal only.

    Args:
        gateway_id (str | Unset):
        resolution (GetCoverageResolution | Unset):  Default: 9.
        bbox (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CoverageCollection | Error]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        resolution=resolution,
        bbox=bbox,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    gateway_id: str | Unset = UNSET,
    resolution: GetCoverageResolution | Unset = 9,
    bbox: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> CoverageCollection | Error | None:
    """The org's coverage cells, as GeoJSON

     H3 cells where the org's devices were heard, from devices that report their own position and from
    mapper sessions. Without `gatewayId`, each cell carries its best gateway (highest mean RSSI); with
    it, that gateway's signal only.

    Args:
        gateway_id (str | Unset):
        resolution (GetCoverageResolution | Unset):  Default: 9.
        bbox (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CoverageCollection | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            gateway_id=gateway_id,
            resolution=resolution,
            bbox=bbox,
            x_active_org=x_active_org,
        )
    ).parsed
