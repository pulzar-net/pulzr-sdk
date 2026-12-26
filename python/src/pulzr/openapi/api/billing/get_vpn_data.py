from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.vpn_data import VpnData
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["year"] = year

    params["month"] = month

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/billing/vpn",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | VpnData | None:
    if response.status_code == 200:
        response_200 = VpnData.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | VpnData]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | VpnData]:
    """A month's VPN data, against the plan's allowance

     What the org's VPN devices (Fleet > VPN) sent and received through Pulzr's VPN in a billing month
    (UTC), counted on Pulzr's hub from WireGuard's own counters, per device (the 50 that used most) and
    per day, against the plan's VPN data allowance. A gateway's management tunnel is free and not
    counted. The overage is computed and shown, never charged (`charged` is false). An org billed
    through a reseller gets `coveredBy` and no prices.

    Args:
        year (int | Unset):
        month (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VpnData]
    """

    kwargs = _get_kwargs(
        year=year,
        month=month,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | VpnData | None:
    """A month's VPN data, against the plan's allowance

     What the org's VPN devices (Fleet > VPN) sent and received through Pulzr's VPN in a billing month
    (UTC), counted on Pulzr's hub from WireGuard's own counters, per device (the 50 that used most) and
    per day, against the plan's VPN data allowance. A gateway's management tunnel is free and not
    counted. The overage is computed and shown, never charged (`charged` is false). An org billed
    through a reseller gets `coveredBy` and no prices.

    Args:
        year (int | Unset):
        month (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VpnData
    """

    return sync_detailed(
        client=client,
        year=year,
        month=month,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | VpnData]:
    """A month's VPN data, against the plan's allowance

     What the org's VPN devices (Fleet > VPN) sent and received through Pulzr's VPN in a billing month
    (UTC), counted on Pulzr's hub from WireGuard's own counters, per device (the 50 that used most) and
    per day, against the plan's VPN data allowance. A gateway's management tunnel is free and not
    counted. The overage is computed and shown, never charged (`charged` is false). An org billed
    through a reseller gets `coveredBy` and no prices.

    Args:
        year (int | Unset):
        month (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VpnData]
    """

    kwargs = _get_kwargs(
        year=year,
        month=month,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | VpnData | None:
    """A month's VPN data, against the plan's allowance

     What the org's VPN devices (Fleet > VPN) sent and received through Pulzr's VPN in a billing month
    (UTC), counted on Pulzr's hub from WireGuard's own counters, per device (the 50 that used most) and
    per day, against the plan's VPN data allowance. A gateway's management tunnel is free and not
    counted. The overage is computed and shown, never charged (`charged` is false). An org billed
    through a reseller gets `coveredBy` and no prices.

    Args:
        year (int | Unset):
        month (int | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VpnData
    """

    return (
        await asyncio_detailed(
            client=client,
            year=year,
            month=month,
            x_active_org=x_active_org,
        )
    ).parsed
