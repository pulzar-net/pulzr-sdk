from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/devices/{dev_eui}/frames".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | str | None:
    if response.status_code == 200:
        response_200 = response.text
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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | str]:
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
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Live raw frames for one device (SSE)

     Server-Sent Events. Raw LoRaWAN frames to and from the device as the
    LNS sees them, joins included, or for a Bluetooth device the
    advertisements gateways reported. Nothing is replayed for LoRaWAN; a
    Bluetooth stream opens with its last 20 advertisements.

    - `: open` comment first.
    - `event: frame` (LoRaWAN), data a `Frame`: `{id, time, gatewayTime, timeSource, description, body,
    properties}`. `timeSource` is `gps`, `network` or `chirpstack` (the LNS's own clock).
    - `event: advert` (Bluetooth), data a `Frame` whose `body` is `{mac, devEui, gatewayId, rssi,
    advType, raw, parsed}`; a `: tick` comment every 2 s.
    - `event: end`, data `{"reason":"deadline"}`: the stream closes after an hour, a quiet one
    included. Reconnect.
    - `event: error`, data `{"error": "..."}`: the LNS stream failed.

    Open streams are capped per server process and per organization (5);
    over the cap is 429 with `Retry-After: 30`. Opening a stream is audited.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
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
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Live raw frames for one device (SSE)

     Server-Sent Events. Raw LoRaWAN frames to and from the device as the
    LNS sees them, joins included, or for a Bluetooth device the
    advertisements gateways reported. Nothing is replayed for LoRaWAN; a
    Bluetooth stream opens with its last 20 advertisements.

    - `: open` comment first.
    - `event: frame` (LoRaWAN), data a `Frame`: `{id, time, gatewayTime, timeSource, description, body,
    properties}`. `timeSource` is `gps`, `network` or `chirpstack` (the LNS's own clock).
    - `event: advert` (Bluetooth), data a `Frame` whose `body` is `{mac, devEui, gatewayId, rssi,
    advType, raw, parsed}`; a `: tick` comment every 2 s.
    - `event: end`, data `{"reason":"deadline"}`: the stream closes after an hour, a quiet one
    included. Reconnect.
    - `event: error`, data `{"error": "..."}`: the LNS stream failed.

    Open streams are capped per server process and per organization (5);
    over the cap is 429 with `Retry-After: 30`. Opening a stream is audited.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return sync_detailed(
        dev_eui=dev_eui,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Live raw frames for one device (SSE)

     Server-Sent Events. Raw LoRaWAN frames to and from the device as the
    LNS sees them, joins included, or for a Bluetooth device the
    advertisements gateways reported. Nothing is replayed for LoRaWAN; a
    Bluetooth stream opens with its last 20 advertisements.

    - `: open` comment first.
    - `event: frame` (LoRaWAN), data a `Frame`: `{id, time, gatewayTime, timeSource, description, body,
    properties}`. `timeSource` is `gps`, `network` or `chirpstack` (the LNS's own clock).
    - `event: advert` (Bluetooth), data a `Frame` whose `body` is `{mac, devEui, gatewayId, rssi,
    advType, raw, parsed}`; a `: tick` comment every 2 s.
    - `event: end`, data `{"reason":"deadline"}`: the stream closes after an hour, a quiet one
    included. Reconnect.
    - `event: error`, data `{"error": "..."}`: the LNS stream failed.

    Open streams are capped per server process and per organization (5);
    over the cap is 429 with `Retry-After: 30`. Opening a stream is audited.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Live raw frames for one device (SSE)

     Server-Sent Events. Raw LoRaWAN frames to and from the device as the
    LNS sees them, joins included, or for a Bluetooth device the
    advertisements gateways reported. Nothing is replayed for LoRaWAN; a
    Bluetooth stream opens with its last 20 advertisements.

    - `: open` comment first.
    - `event: frame` (LoRaWAN), data a `Frame`: `{id, time, gatewayTime, timeSource, description, body,
    properties}`. `timeSource` is `gps`, `network` or `chirpstack` (the LNS's own clock).
    - `event: advert` (Bluetooth), data a `Frame` whose `body` is `{mac, devEui, gatewayId, rssi,
    advType, raw, parsed}`; a `: tick` comment every 2 s.
    - `event: end`, data `{"reason":"deadline"}`: the stream closes after an hour, a quiet one
    included. Reconnect.
    - `event: error`, data `{"error": "..."}`: the LNS stream failed.

    Open streams are capped per server process and per organization (5);
    over the cap is 429 with `Retry-After: 30`. Opening a stream is audited.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
