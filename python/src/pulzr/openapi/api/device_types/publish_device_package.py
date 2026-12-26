from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.publish_device_package_request import PublishDevicePackageRequest
from ...models.publish_device_package_response import PublishDevicePackageResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_type_id: UUID,
    *,
    body: PublishDevicePackageRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/device-types/{device_type_id}/package".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | PublishDevicePackageResponse | None:
    if response.status_code == 200:
        response_200 = PublishDevicePackageResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | PublishDevicePackageResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PublishDevicePackageRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | PublishDevicePackageResponse]:
    """Publish a revision of an IP device type's package

     device.json and commands.json as text, exactly as the firmware was built from them: the revision's
    hash, `sha256:` over device.json, a zero byte and commands.json, is what a device built from them
    reports. Checked whole and deployed unless `deploy` is false; with `hash` alone, deploys a revision
    already kept. Refused for a type linked to GitHub, which takes its package from the branch. A
    LoRaWAN or Bluetooth type's package is device.json (its `setup` command and `phone` allow-list) with
    `commands` `[]` and its codec as `decoder`. Org admins.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (PublishDevicePackageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PublishDevicePackageResponse]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PublishDevicePackageRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | PublishDevicePackageResponse | None:
    """Publish a revision of an IP device type's package

     device.json and commands.json as text, exactly as the firmware was built from them: the revision's
    hash, `sha256:` over device.json, a zero byte and commands.json, is what a device built from them
    reports. Checked whole and deployed unless `deploy` is false; with `hash` alone, deploys a revision
    already kept. Refused for a type linked to GitHub, which takes its package from the branch. A
    LoRaWAN or Bluetooth type's package is device.json (its `setup` command and `phone` allow-list) with
    `commands` `[]` and its codec as `decoder`. Org admins.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (PublishDevicePackageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PublishDevicePackageResponse
    """

    return sync_detailed(
        device_type_id=device_type_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PublishDevicePackageRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | PublishDevicePackageResponse]:
    """Publish a revision of an IP device type's package

     device.json and commands.json as text, exactly as the firmware was built from them: the revision's
    hash, `sha256:` over device.json, a zero byte and commands.json, is what a device built from them
    reports. Checked whole and deployed unless `deploy` is false; with `hash` alone, deploys a revision
    already kept. Refused for a type linked to GitHub, which takes its package from the branch. A
    LoRaWAN or Bluetooth type's package is device.json (its `setup` command and `phone` allow-list) with
    `commands` `[]` and its codec as `decoder`. Org admins.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (PublishDevicePackageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PublishDevicePackageResponse]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PublishDevicePackageRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | PublishDevicePackageResponse | None:
    """Publish a revision of an IP device type's package

     device.json and commands.json as text, exactly as the firmware was built from them: the revision's
    hash, `sha256:` over device.json, a zero byte and commands.json, is what a device built from them
    reports. Checked whole and deployed unless `deploy` is false; with `hash` alone, deploys a revision
    already kept. Refused for a type linked to GitHub, which takes its package from the branch. A
    LoRaWAN or Bluetooth type's package is device.json (its `setup` command and `phone` allow-list) with
    `commands` `[]` and its codec as `decoder`. Org admins.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (PublishDevicePackageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PublishDevicePackageResponse
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
