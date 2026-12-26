from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.coverage_at import CoverageAt
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    latitude: float,
    longitude: float,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["latitude"] = latitude

    params["longitude"] = longitude

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/coverage/at",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CoverageAt | Error | None:
    if response.status_code == 200:
        response_200 = CoverageAt.from_dict(response.json())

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
) -> Response[CoverageAt | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    latitude: float,
    longitude: float,
    x_active_org: str | Unset = UNSET,
) -> Response[CoverageAt | Error]:
    """What was heard at a point

     Each gateway's signal in the point's resolution-9 cell, widening to 8 and then 7 until there is
    something to report. `heard: false` means nothing was measured near here, which is not the same as
    no coverage.

    Args:
        latitude (float):
        longitude (float):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CoverageAt | Error]
    """

    kwargs = _get_kwargs(
        latitude=latitude,
        longitude=longitude,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    latitude: float,
    longitude: float,
    x_active_org: str | Unset = UNSET,
) -> CoverageAt | Error | None:
    """What was heard at a point

     Each gateway's signal in the point's resolution-9 cell, widening to 8 and then 7 until there is
    something to report. `heard: false` means nothing was measured near here, which is not the same as
    no coverage.

    Args:
        latitude (float):
        longitude (float):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CoverageAt | Error
    """

    return sync_detailed(
        client=client,
        latitude=latitude,
        longitude=longitude,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    latitude: float,
    longitude: float,
    x_active_org: str | Unset = UNSET,
) -> Response[CoverageAt | Error]:
    """What was heard at a point

     Each gateway's signal in the point's resolution-9 cell, widening to 8 and then 7 until there is
    something to report. `heard: false` means nothing was measured near here, which is not the same as
    no coverage.

    Args:
        latitude (float):
        longitude (float):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CoverageAt | Error]
    """

    kwargs = _get_kwargs(
        latitude=latitude,
        longitude=longitude,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    latitude: float,
    longitude: float,
    x_active_org: str | Unset = UNSET,
) -> CoverageAt | Error | None:
    """What was heard at a point

     Each gateway's signal in the point's resolution-9 cell, widening to 8 and then 7 until there is
    something to report. `heard: false` means nothing was measured near here, which is not the same as
    no coverage.

    Args:
        latitude (float):
        longitude (float):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CoverageAt | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            latitude=latitude,
            longitude=longitude,
            x_active_org=x_active_org,
        )
    ).parsed
