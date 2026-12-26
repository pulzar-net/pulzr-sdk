from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.adopt_repository_device_request import AdoptRepositoryDeviceRequest
from ...models.adopt_repository_device_response_409 import (
    AdoptRepositoryDeviceResponse409,
)
from ...models.device_type import DeviceType
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: AdoptRepositoryDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/device-types/from-repository",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdoptRepositoryDeviceResponse409 | DeviceType | Error | None:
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
        response_409 = AdoptRepositoryDeviceResponse409.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AdoptRepositoryDeviceResponse409 | DeviceType | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdoptRepositoryDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AdoptRepositoryDeviceResponse409 | DeviceType | Error]:
    """Adopt a device from a device catalog

     A device type of this organization from a device catalog (The Things Network repository, or
    ChirpStack's device profiles with `source: chirpstack`): the device's decoder as its first revision
    and its worked examples as that revision's tests. The type records where it came from
    (`repository`). Deploys nothing.
    A 409 carries the type this organization already has for that device, adopted earlier or of the same
    vendor and model.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AdoptRepositoryDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdoptRepositoryDeviceResponse409 | DeviceType | Error]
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
    body: AdoptRepositoryDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> AdoptRepositoryDeviceResponse409 | DeviceType | Error | None:
    """Adopt a device from a device catalog

     A device type of this organization from a device catalog (The Things Network repository, or
    ChirpStack's device profiles with `source: chirpstack`): the device's decoder as its first revision
    and its worked examples as that revision's tests. The type records where it came from
    (`repository`). Deploys nothing.
    A 409 carries the type this organization already has for that device, adopted earlier or of the same
    vendor and model.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AdoptRepositoryDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdoptRepositoryDeviceResponse409 | DeviceType | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AdoptRepositoryDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AdoptRepositoryDeviceResponse409 | DeviceType | Error]:
    """Adopt a device from a device catalog

     A device type of this organization from a device catalog (The Things Network repository, or
    ChirpStack's device profiles with `source: chirpstack`): the device's decoder as its first revision
    and its worked examples as that revision's tests. The type records where it came from
    (`repository`). Deploys nothing.
    A 409 carries the type this organization already has for that device, adopted earlier or of the same
    vendor and model.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AdoptRepositoryDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdoptRepositoryDeviceResponse409 | DeviceType | Error]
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
    body: AdoptRepositoryDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> AdoptRepositoryDeviceResponse409 | DeviceType | Error | None:
    """Adopt a device from a device catalog

     A device type of this organization from a device catalog (The Things Network repository, or
    ChirpStack's device profiles with `source: chirpstack`): the device's decoder as its first revision
    and its worked examples as that revision's tests. The type records where it came from
    (`repository`). Deploys nothing.
    A 409 carries the type this organization already has for that device, adopted earlier or of the same
    vendor and model.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (AdoptRepositoryDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdoptRepositoryDeviceResponse409 | DeviceType | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
