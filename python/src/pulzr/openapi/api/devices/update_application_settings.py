from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application_settings import ApplicationSettings
from ...models.application_settings_update import ApplicationSettingsUpdate
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    application_id: UUID,
    *,
    body: ApplicationSettingsUpdate,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/data/applications/{application_id}/settings".format(
            application_id=quote(str(application_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApplicationSettings | Error | None:
    if response.status_code == 200:
        response_200 = ApplicationSettings.from_dict(response.json())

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
) -> Response[ApplicationSettings | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationSettingsUpdate,
    x_active_org: str | Unset = UNSET,
) -> Response[ApplicationSettings | Error]:
    """Set the dashboard an application opens on

     Org admin (a key needs `org:admin`). Null opens it on its health view.
    When its devices count as offline is their type's and their own
    (`/api/v1/device-types/{deviceTypeId}/reporting`,
    `/api/v1/provisioning/devices/{devEui}/reporting`).

    Args:
        application_id (UUID):  Example: 3f6c2a8e-6d1b-4c55-9a7e-0b1d2c3e4f50.
        x_active_org (str | Unset):  Example: usc.
        body (ApplicationSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationSettings | Error]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationSettingsUpdate,
    x_active_org: str | Unset = UNSET,
) -> ApplicationSettings | Error | None:
    """Set the dashboard an application opens on

     Org admin (a key needs `org:admin`). Null opens it on its health view.
    When its devices count as offline is their type's and their own
    (`/api/v1/device-types/{deviceTypeId}/reporting`,
    `/api/v1/provisioning/devices/{devEui}/reporting`).

    Args:
        application_id (UUID):  Example: 3f6c2a8e-6d1b-4c55-9a7e-0b1d2c3e4f50.
        x_active_org (str | Unset):  Example: usc.
        body (ApplicationSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationSettings | Error
    """

    return sync_detailed(
        application_id=application_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationSettingsUpdate,
    x_active_org: str | Unset = UNSET,
) -> Response[ApplicationSettings | Error]:
    """Set the dashboard an application opens on

     Org admin (a key needs `org:admin`). Null opens it on its health view.
    When its devices count as offline is their type's and their own
    (`/api/v1/device-types/{deviceTypeId}/reporting`,
    `/api/v1/provisioning/devices/{devEui}/reporting`).

    Args:
        application_id (UUID):  Example: 3f6c2a8e-6d1b-4c55-9a7e-0b1d2c3e4f50.
        x_active_org (str | Unset):  Example: usc.
        body (ApplicationSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationSettings | Error]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationSettingsUpdate,
    x_active_org: str | Unset = UNSET,
) -> ApplicationSettings | Error | None:
    """Set the dashboard an application opens on

     Org admin (a key needs `org:admin`). Null opens it on its health view.
    When its devices count as offline is their type's and their own
    (`/api/v1/device-types/{deviceTypeId}/reporting`,
    `/api/v1/provisioning/devices/{devEui}/reporting`).

    Args:
        application_id (UUID):  Example: 3f6c2a8e-6d1b-4c55-9a7e-0b1d2c3e4f50.
        x_active_org (str | Unset):  Example: usc.
        body (ApplicationSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationSettings | Error
    """

    return (
        await asyncio_detailed(
            application_id=application_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
