from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.adapter_command import AdapterCommand
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.send_adapter_device_command_request import (
    SendAdapterDeviceCommandRequest,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    body: SendAdapterDeviceCommandRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/adapter-devices/{dev_eui}/commands".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdapterCommand | Error | QuotaError | None:
    if response.status_code == 202:
        response_202 = AdapterCommand.from_dict(response.json())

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
) -> Response[AdapterCommand | Error | QuotaError]:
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
    body: SendAdapterDeviceCommandRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AdapterCommand | Error | QuotaError]:
    """Send a command to a device behind an adapter

     `settings.set` with writable fields of the device's register map, or `register.write` with one field
    (or address and function) and a value. The gateway checks every write against the map and refuses
    the whole command otherwise. Or any command the device's type declares in its package's
    commands.json, with params checked against its schema; params it marks `secret: true` (a password)
    are sealed until the command is published, then dropped, and never stored, audited or answered back.
    Answers 202 at once; `result` moves from queued to sent, then ok, refused or failed as the gateway
    answers, or expired. `settings.set` and `register.write` are org admins'; a declared command goes by
    its `role`, as a named command does: one for operators is sent by the application's operators and by
    a `devices:write` key, one for owners by its owners. 409 when the device is offline.

    Args:
        dev_eui (str):
        x_active_org (str | Unset):  Example: usc.
        body (SendAdapterDeviceCommandRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdapterCommand | Error | QuotaError]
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
    body: SendAdapterDeviceCommandRequest,
    x_active_org: str | Unset = UNSET,
) -> AdapterCommand | Error | QuotaError | None:
    """Send a command to a device behind an adapter

     `settings.set` with writable fields of the device's register map, or `register.write` with one field
    (or address and function) and a value. The gateway checks every write against the map and refuses
    the whole command otherwise. Or any command the device's type declares in its package's
    commands.json, with params checked against its schema; params it marks `secret: true` (a password)
    are sealed until the command is published, then dropped, and never stored, audited or answered back.
    Answers 202 at once; `result` moves from queued to sent, then ok, refused or failed as the gateway
    answers, or expired. `settings.set` and `register.write` are org admins'; a declared command goes by
    its `role`, as a named command does: one for operators is sent by the application's operators and by
    a `devices:write` key, one for owners by its owners. 409 when the device is offline.

    Args:
        dev_eui (str):
        x_active_org (str | Unset):  Example: usc.
        body (SendAdapterDeviceCommandRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdapterCommand | Error | QuotaError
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
    body: SendAdapterDeviceCommandRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AdapterCommand | Error | QuotaError]:
    """Send a command to a device behind an adapter

     `settings.set` with writable fields of the device's register map, or `register.write` with one field
    (or address and function) and a value. The gateway checks every write against the map and refuses
    the whole command otherwise. Or any command the device's type declares in its package's
    commands.json, with params checked against its schema; params it marks `secret: true` (a password)
    are sealed until the command is published, then dropped, and never stored, audited or answered back.
    Answers 202 at once; `result` moves from queued to sent, then ok, refused or failed as the gateway
    answers, or expired. `settings.set` and `register.write` are org admins'; a declared command goes by
    its `role`, as a named command does: one for operators is sent by the application's operators and by
    a `devices:write` key, one for owners by its owners. 409 when the device is offline.

    Args:
        dev_eui (str):
        x_active_org (str | Unset):  Example: usc.
        body (SendAdapterDeviceCommandRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdapterCommand | Error | QuotaError]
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
    body: SendAdapterDeviceCommandRequest,
    x_active_org: str | Unset = UNSET,
) -> AdapterCommand | Error | QuotaError | None:
    """Send a command to a device behind an adapter

     `settings.set` with writable fields of the device's register map, or `register.write` with one field
    (or address and function) and a value. The gateway checks every write against the map and refuses
    the whole command otherwise. Or any command the device's type declares in its package's
    commands.json, with params checked against its schema; params it marks `secret: true` (a password)
    are sealed until the command is published, then dropped, and never stored, audited or answered back.
    Answers 202 at once; `result` moves from queued to sent, then ok, refused or failed as the gateway
    answers, or expired. `settings.set` and `register.write` are org admins'; a declared command goes by
    its `role`, as a named command does: one for operators is sent by the application's operators and by
    a `devices:write` key, one for owners by its owners. 409 when the device is offline.

    Args:
        dev_eui (str):
        x_active_org (str | Unset):  Example: usc.
        body (SendAdapterDeviceCommandRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdapterCommand | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
