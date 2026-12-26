from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_device_login_response import GetDeviceLoginResponse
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
        "url": "/api/v1/devices/{dev_eui}/login".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetDeviceLoginResponse | None:
    if response.status_code == 200:
        response_200 = GetDeviceLoginResponse.from_dict(response.json())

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
) -> Response[Error | GetDeviceLoginResponse]:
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
) -> Response[Error | GetDeviceLoginResponse]:
    """A device's stored login, for a service that signs in to the device

     The login kept in Settings > Device Login (an IP device's, or the one a device behind a gateway
    uses), in clear, so a service that talks to the device itself (an RTSP or ONVIF client through a
    site tunnel) needs no copy of its own: fetch it each time you connect, and again when the device
    answers 401. Only an API key with `devices:logins` reaches this, which only an org admin can give a
    key, and only while its owner is one; a person's token is refused. Each answer is in the org's audit
    log as `device.login.read`. Never cache it on disk. See docs/device-logins.md.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDeviceLoginResponse]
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
) -> Error | GetDeviceLoginResponse | None:
    """A device's stored login, for a service that signs in to the device

     The login kept in Settings > Device Login (an IP device's, or the one a device behind a gateway
    uses), in clear, so a service that talks to the device itself (an RTSP or ONVIF client through a
    site tunnel) needs no copy of its own: fetch it each time you connect, and again when the device
    answers 401. Only an API key with `devices:logins` reaches this, which only an org admin can give a
    key, and only while its owner is one; a person's token is refused. Each answer is in the org's audit
    log as `device.login.read`. Never cache it on disk. See docs/device-logins.md.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDeviceLoginResponse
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
) -> Response[Error | GetDeviceLoginResponse]:
    """A device's stored login, for a service that signs in to the device

     The login kept in Settings > Device Login (an IP device's, or the one a device behind a gateway
    uses), in clear, so a service that talks to the device itself (an RTSP or ONVIF client through a
    site tunnel) needs no copy of its own: fetch it each time you connect, and again when the device
    answers 401. Only an API key with `devices:logins` reaches this, which only an org admin can give a
    key, and only while its owner is one; a person's token is refused. Each answer is in the org's audit
    log as `device.login.read`. Never cache it on disk. See docs/device-logins.md.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDeviceLoginResponse]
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
) -> Error | GetDeviceLoginResponse | None:
    """A device's stored login, for a service that signs in to the device

     The login kept in Settings > Device Login (an IP device's, or the one a device behind a gateway
    uses), in clear, so a service that talks to the device itself (an RTSP or ONVIF client through a
    site tunnel) needs no copy of its own: fetch it each time you connect, and again when the device
    answers 401. Only an API key with `devices:logins` reaches this, which only an org admin can give a
    key, and only while its owner is one; a person's token is refused. Each answer is in the org's audit
    log as `device.login.read`. Never cache it on disk. See docs/device-logins.md.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDeviceLoginResponse
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
