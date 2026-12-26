from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.propose_ip_device_settings_request import ProposeIpDeviceSettingsRequest
from ...models.propose_ip_device_settings_response_202 import (
    ProposeIpDeviceSettingsResponse202,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    body: ProposeIpDeviceSettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/ip-devices/{dev_eui}/settings".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ProposeIpDeviceSettingsResponse202 | None:
    if response.status_code == 202:
        response_202 = ProposeIpDeviceSettingsResponse202.from_dict(response.json())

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
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ProposeIpDeviceSettingsResponse202]:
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
    body: ProposeIpDeviceSettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ProposeIpDeviceSettingsResponse202]:
    """Propose a settings change to an IP device

     A `settings.set` command: answered 202 at once, the device's answer arriving on the command's row
    (`GET /api/v1/devices/{devEui}/commands`) and as a `command.result` event. Each key is the owner's
    unless the settings schema marks it `role: operator`. An offline device is sent nothing (409).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (ProposeIpDeviceSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProposeIpDeviceSettingsResponse202]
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
    body: ProposeIpDeviceSettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | ProposeIpDeviceSettingsResponse202 | None:
    """Propose a settings change to an IP device

     A `settings.set` command: answered 202 at once, the device's answer arriving on the command's row
    (`GET /api/v1/devices/{devEui}/commands`) and as a `command.result` event. Each key is the owner's
    unless the settings schema marks it `role: operator`. An offline device is sent nothing (409).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (ProposeIpDeviceSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProposeIpDeviceSettingsResponse202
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
    body: ProposeIpDeviceSettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ProposeIpDeviceSettingsResponse202]:
    """Propose a settings change to an IP device

     A `settings.set` command: answered 202 at once, the device's answer arriving on the command's row
    (`GET /api/v1/devices/{devEui}/commands`) and as a `command.result` event. Each key is the owner's
    unless the settings schema marks it `role: operator`. An offline device is sent nothing (409).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (ProposeIpDeviceSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProposeIpDeviceSettingsResponse202]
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
    body: ProposeIpDeviceSettingsRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | ProposeIpDeviceSettingsResponse202 | None:
    """Propose a settings change to an IP device

     A `settings.set` command: answered 202 at once, the device's answer arriving on the command's row
    (`GET /api/v1/devices/{devEui}/commands`) and as a `command.result` event. Each key is the owner's
    unless the settings schema marks it `role: operator`. An offline device is sent nothing (409).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (ProposeIpDeviceSettingsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProposeIpDeviceSettingsResponse202
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
