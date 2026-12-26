from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.change_gateway_settings_request import ChangeGatewaySettingsRequest
from ...models.change_gateway_settings_response import ChangeGatewaySettingsResponse
from ...models.change_gateway_settings_response_409 import (
    ChangeGatewaySettingsResponse409,
)
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    gateway_id: str,
    *,
    body: ChangeGatewaySettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/gateway-ops/{gateway_id}/settings/changes".format(
            gateway_id=quote(str(gateway_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error | None:
    if response.status_code == 202:
        response_202 = ChangeGatewaySettingsResponse.from_dict(response.json())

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
        response_409 = ChangeGatewaySettingsResponse409.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeGatewaySettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error]:
    """Change a PulzrOS gateway's settings

     Org admin of the owner, as a person: the gateway's own console is signed
    in to as whoever asks and its audit log names them, so an API key or an
    agent is refused. One request is one batch, applied in order, and
    answered 202 with a row per change; each ends `applied`, `failed`,
    `conflict` (the value was changed at the gateway after it was asked
    for, so nothing was sent) or `expired`, in the history below and as a
    `gateway.setting_changed` event.

    A `patch` names only what is decided, and its shape is the area's:
    `lorawan` `{region, allowCellular, buffer}`; `bluetooth` `{enabled}`;
    `setup-ap` `{enabled, fallback, fallbackAfter}`; `wifi` `{join: {ssid,
    key, allowOpen, saved, eap}}` or `{forget: {ssid}}`; `cellular`
    `{enabled, apn}`; `dns` `{host: {name, ip}, rebind: {protection,
    allowed}, ddns: {enabled, name, zone, uplink, token}}`; `lan`
    `{reserve, policy, cellular, expose}`; `speedtest` `{schedule: {every},
    run}`; `gnss` `{source, slot, device, baud, detect, sync}`. A `null`
    address removes a name, reservation or exposed port. On PulzrOS 0.3.x
    only `lorawan`, `bluetooth` and `setup-ap` can be changed. A change
    that could cut the gateway off from here (WiFi or cellular while it is
    the way in) is refused until the gateway can undo it itself.

    Over a SIM the request is refused with 409 and `cellular: true`, and
    the estimated `bytes`, unless `overCellular` is true. `waitFor` is
    `now` (the default), `free-path` (hold until a path that is not a SIM)
    or `reconnect`; a gateway with no path holds the change for 72 hours,
    except a network change (`wifi`, `cellular`), which is sent only while
    somebody watches.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (ChangeGatewaySettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeGatewaySettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error | None:
    """Change a PulzrOS gateway's settings

     Org admin of the owner, as a person: the gateway's own console is signed
    in to as whoever asks and its audit log names them, so an API key or an
    agent is refused. One request is one batch, applied in order, and
    answered 202 with a row per change; each ends `applied`, `failed`,
    `conflict` (the value was changed at the gateway after it was asked
    for, so nothing was sent) or `expired`, in the history below and as a
    `gateway.setting_changed` event.

    A `patch` names only what is decided, and its shape is the area's:
    `lorawan` `{region, allowCellular, buffer}`; `bluetooth` `{enabled}`;
    `setup-ap` `{enabled, fallback, fallbackAfter}`; `wifi` `{join: {ssid,
    key, allowOpen, saved, eap}}` or `{forget: {ssid}}`; `cellular`
    `{enabled, apn}`; `dns` `{host: {name, ip}, rebind: {protection,
    allowed}, ddns: {enabled, name, zone, uplink, token}}`; `lan`
    `{reserve, policy, cellular, expose}`; `speedtest` `{schedule: {every},
    run}`; `gnss` `{source, slot, device, baud, detect, sync}`. A `null`
    address removes a name, reservation or exposed port. On PulzrOS 0.3.x
    only `lorawan`, `bluetooth` and `setup-ap` can be changed. A change
    that could cut the gateway off from here (WiFi or cellular while it is
    the way in) is refused until the gateway can undo it itself.

    Over a SIM the request is refused with 409 and `cellular: true`, and
    the estimated `bytes`, unless `overCellular` is true. `waitFor` is
    `now` (the default), `free-path` (hold until a path that is not a SIM)
    or `reconnect`; a gateway with no path holds the change for 72 hours,
    except a network change (`wifi`, `cellular`), which is sent only while
    somebody watches.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (ChangeGatewaySettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error
    """

    return sync_detailed(
        gateway_id=gateway_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeGatewaySettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error]:
    """Change a PulzrOS gateway's settings

     Org admin of the owner, as a person: the gateway's own console is signed
    in to as whoever asks and its audit log names them, so an API key or an
    agent is refused. One request is one batch, applied in order, and
    answered 202 with a row per change; each ends `applied`, `failed`,
    `conflict` (the value was changed at the gateway after it was asked
    for, so nothing was sent) or `expired`, in the history below and as a
    `gateway.setting_changed` event.

    A `patch` names only what is decided, and its shape is the area's:
    `lorawan` `{region, allowCellular, buffer}`; `bluetooth` `{enabled}`;
    `setup-ap` `{enabled, fallback, fallbackAfter}`; `wifi` `{join: {ssid,
    key, allowOpen, saved, eap}}` or `{forget: {ssid}}`; `cellular`
    `{enabled, apn}`; `dns` `{host: {name, ip}, rebind: {protection,
    allowed}, ddns: {enabled, name, zone, uplink, token}}`; `lan`
    `{reserve, policy, cellular, expose}`; `speedtest` `{schedule: {every},
    run}`; `gnss` `{source, slot, device, baud, detect, sync}`. A `null`
    address removes a name, reservation or exposed port. On PulzrOS 0.3.x
    only `lorawan`, `bluetooth` and `setup-ap` can be changed. A change
    that could cut the gateway off from here (WiFi or cellular while it is
    the way in) is refused until the gateway can undo it itself.

    Over a SIM the request is refused with 409 and `cellular: true`, and
    the estimated `bytes`, unless `overCellular` is true. `waitFor` is
    `now` (the default), `free-path` (hold until a path that is not a SIM)
    or `reconnect`; a gateway with no path holds the change for 72 hours,
    except a network change (`wifi`, `cellular`), which is sent only while
    somebody watches.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (ChangeGatewaySettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error]
    """

    kwargs = _get_kwargs(
        gateway_id=gateway_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    gateway_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ChangeGatewaySettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error | None:
    """Change a PulzrOS gateway's settings

     Org admin of the owner, as a person: the gateway's own console is signed
    in to as whoever asks and its audit log names them, so an API key or an
    agent is refused. One request is one batch, applied in order, and
    answered 202 with a row per change; each ends `applied`, `failed`,
    `conflict` (the value was changed at the gateway after it was asked
    for, so nothing was sent) or `expired`, in the history below and as a
    `gateway.setting_changed` event.

    A `patch` names only what is decided, and its shape is the area's:
    `lorawan` `{region, allowCellular, buffer}`; `bluetooth` `{enabled}`;
    `setup-ap` `{enabled, fallback, fallbackAfter}`; `wifi` `{join: {ssid,
    key, allowOpen, saved, eap}}` or `{forget: {ssid}}`; `cellular`
    `{enabled, apn}`; `dns` `{host: {name, ip}, rebind: {protection,
    allowed}, ddns: {enabled, name, zone, uplink, token}}`; `lan`
    `{reserve, policy, cellular, expose}`; `speedtest` `{schedule: {every},
    run}`; `gnss` `{source, slot, device, baud, detect, sync}`. A `null`
    address removes a name, reservation or exposed port. On PulzrOS 0.3.x
    only `lorawan`, `bluetooth` and `setup-ap` can be changed. A change
    that could cut the gateway off from here (WiFi or cellular while it is
    the way in) is refused until the gateway can undo it itself.

    Over a SIM the request is refused with 409 and `cellular: true`, and
    the estimated `bytes`, unless `overCellular` is true. `waitFor` is
    `now` (the default), `free-path` (hold until a path that is not a SIM)
    or `reconnect`; a gateway with no path holds the change for 72 hours,
    except a network change (`wifi`, `cellular`), which is sent only while
    somebody watches.

    Args:
        gateway_id (str):  Example: ac1f09fffe0b1c2d.
        x_active_org (str | Unset):  Example: usc.
        body (ChangeGatewaySettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChangeGatewaySettingsResponse | ChangeGatewaySettingsResponse409 | Error
    """

    return (
        await asyncio_detailed(
            gateway_id=gateway_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
