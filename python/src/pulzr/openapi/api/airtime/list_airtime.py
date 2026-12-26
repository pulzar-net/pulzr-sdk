import datetime
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.org_airtime import OrgAirtime
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    day: datetime.date | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    json_day: str | Unset = UNSET
    if not isinstance(day, Unset):
        json_day = day.isoformat()
    params["day"] = json_day

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/airtime",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | OrgAirtime | None:
    if response.status_code == 200:
        response_200 = OrgAirtime.from_dict(response.json())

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
) -> Response[Error | OrgAirtime]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    day: datetime.date | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | OrgAirtime]:
    """The org's devices on one day, heaviest first

     Ranked by the larger of each device's two shares of its allowance (uplink airtime, downlinks). A
    device over either is in `exceeding`, and was sent `device.fair_use_exceeded` once that day. Nothing
    is ever dropped.

    Args:
        day (datetime.date | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OrgAirtime]
    """

    kwargs = _get_kwargs(
        day=day,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    day: datetime.date | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Error | OrgAirtime | None:
    """The org's devices on one day, heaviest first

     Ranked by the larger of each device's two shares of its allowance (uplink airtime, downlinks). A
    device over either is in `exceeding`, and was sent `device.fair_use_exceeded` once that day. Nothing
    is ever dropped.

    Args:
        day (datetime.date | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OrgAirtime
    """

    return sync_detailed(
        client=client,
        day=day,
        limit=limit,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    day: datetime.date | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | OrgAirtime]:
    """The org's devices on one day, heaviest first

     Ranked by the larger of each device's two shares of its allowance (uplink airtime, downlinks). A
    device over either is in `exceeding`, and was sent `device.fair_use_exceeded` once that day. Nothing
    is ever dropped.

    Args:
        day (datetime.date | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OrgAirtime]
    """

    kwargs = _get_kwargs(
        day=day,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    day: datetime.date | Unset = UNSET,
    limit: int | Unset = 50,
    x_active_org: str | Unset = UNSET,
) -> Error | OrgAirtime | None:
    """The org's devices on one day, heaviest first

     Ranked by the larger of each device's two shares of its allowance (uplink airtime, downlinks). A
    device over either is in `exceeding`, and was sent `device.fair_use_exceeded` once that day. Nothing
    is ever dropped.

    Args:
        day (datetime.date | Unset):
        limit (int | Unset):  Default: 50.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OrgAirtime
    """

    return (
        await asyncio_detailed(
            client=client,
            day=day,
            limit=limit,
            x_active_org=x_active_org,
        )
    ).parsed
