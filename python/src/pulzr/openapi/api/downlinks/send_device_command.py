from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.command_request import CommandRequest
from ...models.error import Error
from ...models.sent_command import SentCommand
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    command_id: str,
    *,
    body: CommandRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/devices/{dev_eui}/commands/{command_id}".format(
            dev_eui=quote(str(dev_eui), safe=""),
            command_id=quote(str(command_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SentCommand | None:
    if response.status_code == 201:
        response_201 = SentCommand.from_dict(response.json())

        return response_201

    if response.status_code == 202:
        response_202 = SentCommand.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SentCommand]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dev_eui: str,
    command_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CommandRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SentCommand]:
    """Send a named command

     An operator sends the commands whose `role` is `operator`; the application's owners and org admins
    send any. A key's owner must hold the role. Arguments are checked against the command's bounds
    before anything is
    sent. LoRaWAN: encoded and queued as a downlink, 201. Bluetooth:
    queued for a gateway to relay, 202; the outcome arrives in `relay` on
    this command in the history, commonly within a minute. `confirmed`
    overrides the command's default (LoRaWAN only).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        command_id (str):  Example: set_base_time.
        x_active_org (str | Unset):  Example: usc.
        body (CommandRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SentCommand]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        command_id=command_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dev_eui: str,
    command_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CommandRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | SentCommand | None:
    """Send a named command

     An operator sends the commands whose `role` is `operator`; the application's owners and org admins
    send any. A key's owner must hold the role. Arguments are checked against the command's bounds
    before anything is
    sent. LoRaWAN: encoded and queued as a downlink, 201. Bluetooth:
    queued for a gateway to relay, 202; the outcome arrives in `relay` on
    this command in the history, commonly within a minute. `confirmed`
    overrides the command's default (LoRaWAN only).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        command_id (str):  Example: set_base_time.
        x_active_org (str | Unset):  Example: usc.
        body (CommandRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SentCommand
    """

    return sync_detailed(
        dev_eui=dev_eui,
        command_id=command_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    command_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CommandRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SentCommand]:
    """Send a named command

     An operator sends the commands whose `role` is `operator`; the application's owners and org admins
    send any. A key's owner must hold the role. Arguments are checked against the command's bounds
    before anything is
    sent. LoRaWAN: encoded and queued as a downlink, 201. Bluetooth:
    queued for a gateway to relay, 202; the outcome arrives in `relay` on
    this command in the history, commonly within a minute. `confirmed`
    overrides the command's default (LoRaWAN only).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        command_id (str):  Example: set_base_time.
        x_active_org (str | Unset):  Example: usc.
        body (CommandRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SentCommand]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        command_id=command_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    command_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CommandRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | SentCommand | None:
    """Send a named command

     An operator sends the commands whose `role` is `operator`; the application's owners and org admins
    send any. A key's owner must hold the role. Arguments are checked against the command's bounds
    before anything is
    sent. LoRaWAN: encoded and queued as a downlink, 201. Bluetooth:
    queued for a gateway to relay, 202; the outcome arrives in `relay` on
    this command in the history, commonly within a minute. `confirmed`
    overrides the command's default (LoRaWAN only).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        command_id (str):  Example: set_base_time.
        x_active_org (str | Unset):  Example: usc.
        body (CommandRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SentCommand
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            command_id=command_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
