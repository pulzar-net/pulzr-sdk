from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_airtime import DeviceAirtime
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    days: int | Unset = 7,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["days"] = days

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/devices/{dev_eui}/airtime".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceAirtime | Error | None:
    if response.status_code == 200:
        response_200 = DeviceAirtime.from_dict(response.json())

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
) -> Response[DeviceAirtime | Error]:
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
    days: int | Unset = 7,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceAirtime | Error]:
    """One device's airtime by day against its plan's fair-use policy

     Time on air per UTC day, computed from each uplink's spreading factor, bandwidth, code rate and
    length by Semtech's formula. Today is read live; earlier days come from the daily totals.
    `uplinksUnmeasured` counts uplinks with no airtime (stored before airtime was recorded, or a
    modulation the formula does not cover). Downlink airtime is a floor: the LNS reports a downlink's
    modulation, not its length.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        days (int | Unset):  Default: 7.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceAirtime | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        days=days,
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
    days: int | Unset = 7,
    x_active_org: str | Unset = UNSET,
) -> DeviceAirtime | Error | None:
    """One device's airtime by day against its plan's fair-use policy

     Time on air per UTC day, computed from each uplink's spreading factor, bandwidth, code rate and
    length by Semtech's formula. Today is read live; earlier days come from the daily totals.
    `uplinksUnmeasured` counts uplinks with no airtime (stored before airtime was recorded, or a
    modulation the formula does not cover). Downlink airtime is a floor: the LNS reports a downlink's
    modulation, not its length.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        days (int | Unset):  Default: 7.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceAirtime | Error
    """

    return sync_detailed(
        dev_eui=dev_eui,
        client=client,
        days=days,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = 7,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceAirtime | Error]:
    """One device's airtime by day against its plan's fair-use policy

     Time on air per UTC day, computed from each uplink's spreading factor, bandwidth, code rate and
    length by Semtech's formula. Today is read live; earlier days come from the daily totals.
    `uplinksUnmeasured` counts uplinks with no airtime (stored before airtime was recorded, or a
    modulation the formula does not cover). Downlink airtime is a floor: the LNS reports a downlink's
    modulation, not its length.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        days (int | Unset):  Default: 7.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceAirtime | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        days=days,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = 7,
    x_active_org: str | Unset = UNSET,
) -> DeviceAirtime | Error | None:
    """One device's airtime by day against its plan's fair-use policy

     Time on air per UTC day, computed from each uplink's spreading factor, bandwidth, code rate and
    length by Semtech's formula. Today is read live; earlier days come from the daily totals.
    `uplinksUnmeasured` counts uplinks with no airtime (stored before airtime was recorded, or a
    modulation the formula does not cover). Downlink airtime is a floor: the LNS reports a downlink's
    modulation, not its length.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        days (int | Unset):  Default: 7.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceAirtime | Error
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            days=days,
            x_active_org=x_active_org,
        )
    ).parsed
