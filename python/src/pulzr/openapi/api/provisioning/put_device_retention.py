from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_retention import DeviceRetention
from ...models.error import Error
from ...models.put_device_retention_request import PutDeviceRetentionRequest
from ...types import Response


def _get_kwargs(
    dev_eui: str,
    *,
    body: PutDeviceRetentionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/provisioning/devices/{dev_eui}/retention".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceRetention | Error | None:
    if response.status_code == 200:
        response_200 = DeviceRetention.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceRetention | Error]:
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
    body: PutDeviceRetentionRequest,
) -> Response[DeviceRetention | Error]:
    """Set how long a device's data is kept

     Application owners and org admins. Shorter than the organization's retention, at least 24 hours: the
    device's uplinks and readings older than this are deleted once a day, and cannot be recovered. What
    was deleted is still counted in usage. Null keeps them as long as the organization does; a unit
    behind an adapter then takes its adapter's.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        body (PutDeviceRetentionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceRetention | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutDeviceRetentionRequest,
) -> DeviceRetention | Error | None:
    """Set how long a device's data is kept

     Application owners and org admins. Shorter than the organization's retention, at least 24 hours: the
    device's uplinks and readings older than this are deleted once a day, and cannot be recovered. What
    was deleted is still counted in usage. Null keeps them as long as the organization does; a unit
    behind an adapter then takes its adapter's.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        body (PutDeviceRetentionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceRetention | Error
    """

    return sync_detailed(
        dev_eui=dev_eui,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutDeviceRetentionRequest,
) -> Response[DeviceRetention | Error]:
    """Set how long a device's data is kept

     Application owners and org admins. Shorter than the organization's retention, at least 24 hours: the
    device's uplinks and readings older than this are deleted once a day, and cannot be recovered. What
    was deleted is still counted in usage. Null keeps them as long as the organization does; a unit
    behind an adapter then takes its adapter's.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        body (PutDeviceRetentionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceRetention | Error]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutDeviceRetentionRequest,
) -> DeviceRetention | Error | None:
    """Set how long a device's data is kept

     Application owners and org admins. Shorter than the organization's retention, at least 24 hours: the
    device's uplinks and readings older than this are deleted once a day, and cannot be recovered. What
    was deleted is still counted in usage. Null keeps them as long as the organization does; a unit
    behind an adapter then takes its adapter's.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        body (PutDeviceRetentionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceRetention | Error
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
        )
    ).parsed
