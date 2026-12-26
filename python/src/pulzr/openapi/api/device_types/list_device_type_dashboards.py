from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_device_type_dashboards_response import (
    ListDeviceTypeDashboardsResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_type_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/device-types/{device_type_id}/dashboards".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListDeviceTypeDashboardsResponse | None:
    if response.status_code == 200:
        response_200 = ListDeviceTypeDashboardsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListDeviceTypeDashboardsResponse]:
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
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListDeviceTypeDashboardsResponse]:
    """The dashboards an IP device type's package carries

     Those of its deployed revision, which every device of the type shows, with a `device` variable bound
    to that device. Read-only. To change one, save a copy with `fromPackage` set to its name and
    `deviceTypeId` to the type; the copy is an ordinary dashboard that a republish never touches, and it
    stands in for the original on the type's devices. Empty for a type with no package.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDeviceTypeDashboardsResponse]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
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
    x_active_org: str | Unset = UNSET,
) -> Error | ListDeviceTypeDashboardsResponse | None:
    """The dashboards an IP device type's package carries

     Those of its deployed revision, which every device of the type shows, with a `device` variable bound
    to that device. Read-only. To change one, save a copy with `fromPackage` set to its name and
    `deviceTypeId` to the type; the copy is an ordinary dashboard that a republish never touches, and it
    stands in for the original on the type's devices. Empty for a type with no package.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDeviceTypeDashboardsResponse
    """

    return sync_detailed(
        device_type_id=device_type_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ListDeviceTypeDashboardsResponse]:
    """The dashboards an IP device type's package carries

     Those of its deployed revision, which every device of the type shows, with a `device` variable bound
    to that device. Read-only. To change one, save a copy with `fromPackage` set to its name and
    `deviceTypeId` to the type; the copy is an ordinary dashboard that a republish never touches, and it
    stands in for the original on the type's devices. Empty for a type with no package.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListDeviceTypeDashboardsResponse]
    """

    kwargs = _get_kwargs(
        device_type_id=device_type_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_type_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ListDeviceTypeDashboardsResponse | None:
    """The dashboards an IP device type's package carries

     Those of its deployed revision, which every device of the type shows, with a `device` variable bound
    to that device. Read-only. To change one, save a copy with `fromPackage` set to its name and
    `deviceTypeId` to the type; the copy is an ordinary dashboard that a republish never touches, and it
    stands in for the original on the type's devices. Empty for a type with no package.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListDeviceTypeDashboardsResponse
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
