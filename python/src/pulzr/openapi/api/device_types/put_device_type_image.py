from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_type_image import DeviceTypeImage
from ...models.error import Error
from ...models.put_device_type_image_request import PutDeviceTypeImageRequest
from ...models.put_device_type_image_request_form_data import (
    PutDeviceTypeImageRequestFormData,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_type_id: UUID,
    *,
    body: PutDeviceTypeImageRequestFormData | PutDeviceTypeImageRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/device-types/{device_type_id}/image".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

    if isinstance(body, PutDeviceTypeImageRequestFormData):
        _kwargs["files"] = body.to_multipart()

    if isinstance(body, PutDeviceTypeImageRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceTypeImage | Error | None:
    if response.status_code == 200:
        response_200 = DeviceTypeImage.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 415:
        response_415 = Error.from_dict(response.json())

        return response_415

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceTypeImage | Error]:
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
    body: PutDeviceTypeImageRequestFormData | PutDeviceTypeImageRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceTypeImage | Error]:
    """Replace the type's picture

     Org admin, on a type this organization may edit. A PNG, JPEG, WebP or GIF of up to 16 MB, kept as
    WebP no larger than 1024 px; or, as JSON, a link to where the organization publishes the picture,
    kept as the address only and loaded by browsers from there. Either stays when the repository is read
    again.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (PutDeviceTypeImageRequestFormData):
        body (PutDeviceTypeImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceTypeImage | Error]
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
    body: PutDeviceTypeImageRequestFormData | PutDeviceTypeImageRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> DeviceTypeImage | Error | None:
    """Replace the type's picture

     Org admin, on a type this organization may edit. A PNG, JPEG, WebP or GIF of up to 16 MB, kept as
    WebP no larger than 1024 px; or, as JSON, a link to where the organization publishes the picture,
    kept as the address only and loaded by browsers from there. Either stays when the repository is read
    again.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (PutDeviceTypeImageRequestFormData):
        body (PutDeviceTypeImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceTypeImage | Error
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
    body: PutDeviceTypeImageRequestFormData | PutDeviceTypeImageRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceTypeImage | Error]:
    """Replace the type's picture

     Org admin, on a type this organization may edit. A PNG, JPEG, WebP or GIF of up to 16 MB, kept as
    WebP no larger than 1024 px; or, as JSON, a link to where the organization publishes the picture,
    kept as the address only and loaded by browsers from there. Either stays when the repository is read
    again.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (PutDeviceTypeImageRequestFormData):
        body (PutDeviceTypeImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceTypeImage | Error]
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
    body: PutDeviceTypeImageRequestFormData | PutDeviceTypeImageRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> DeviceTypeImage | Error | None:
    """Replace the type's picture

     Org admin, on a type this organization may edit. A PNG, JPEG, WebP or GIF of up to 16 MB, kept as
    WebP no larger than 1024 px; or, as JSON, a link to where the organization publishes the picture,
    kept as the address only and loaded by browsers from there. Either stays when the repository is read
    again.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (PutDeviceTypeImageRequestFormData):
        body (PutDeviceTypeImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceTypeImage | Error
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
