from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_device_type_from_git_hub_request import (
    CreateDeviceTypeFromGitHubRequest,
)
from ...models.device_type import DeviceType
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateDeviceTypeFromGitHubRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/device-types/from-github",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceType | Error | None:
    if response.status_code == 201:
        response_201 = DeviceType.from_dict(response.json())

        return response_201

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceType | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDeviceTypeFromGitHubRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceType | Error]:
    """Make a device type from a GitHub directory and link it

     A device type made from a directory of a repository the organization's GitHub App can see, and
    linked to it as the type's GitHub tab links one: the branch's commits that touch the directory
    become its revisions. An IP type's directory is its package (`device.json`, `commands.json`,
    `dashboards/`, an optional `decoder.js`), and its newest package is deployed; a LoRaWAN or Bluetooth
    type's holds `decoder.js` and `tests.json`. If anything fails no type is left behind. Needs an
    organization admin.
    A 409 with `deviceType` is the type this organization already has of that vendor and model.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateDeviceTypeFromGitHubRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceType | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDeviceTypeFromGitHubRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceType | Error | None:
    """Make a device type from a GitHub directory and link it

     A device type made from a directory of a repository the organization's GitHub App can see, and
    linked to it as the type's GitHub tab links one: the branch's commits that touch the directory
    become its revisions. An IP type's directory is its package (`device.json`, `commands.json`,
    `dashboards/`, an optional `decoder.js`), and its newest package is deployed; a LoRaWAN or Bluetooth
    type's holds `decoder.js` and `tests.json`. If anything fails no type is left behind. Needs an
    organization admin.
    A 409 with `deviceType` is the type this organization already has of that vendor and model.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateDeviceTypeFromGitHubRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceType | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDeviceTypeFromGitHubRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceType | Error]:
    """Make a device type from a GitHub directory and link it

     A device type made from a directory of a repository the organization's GitHub App can see, and
    linked to it as the type's GitHub tab links one: the branch's commits that touch the directory
    become its revisions. An IP type's directory is its package (`device.json`, `commands.json`,
    `dashboards/`, an optional `decoder.js`), and its newest package is deployed; a LoRaWAN or Bluetooth
    type's holds `decoder.js` and `tests.json`. If anything fails no type is left behind. Needs an
    organization admin.
    A 409 with `deviceType` is the type this organization already has of that vendor and model.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateDeviceTypeFromGitHubRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceType | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDeviceTypeFromGitHubRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceType | Error | None:
    """Make a device type from a GitHub directory and link it

     A device type made from a directory of a repository the organization's GitHub App can see, and
    linked to it as the type's GitHub tab links one: the branch's commits that touch the directory
    become its revisions. An IP type's directory is its package (`device.json`, `commands.json`,
    `dashboards/`, an optional `decoder.js`), and its newest package is deployed; a LoRaWAN or Bluetooth
    type's holds `decoder.js` and `tests.json`. If anything fails no type is left behind. Needs an
    organization admin.
    A 409 with `deviceType` is the type this organization already has of that vendor and model.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (CreateDeviceTypeFromGitHubRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceType | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
