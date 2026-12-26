from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.upload_firmware_image_request_form_data import (
    UploadFirmwareImageRequestFormData,
)
from ...models.upload_firmware_image_response import UploadFirmwareImageResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: UploadFirmwareImageRequestFormData,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/firmware/images",
    }

    _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | UploadFirmwareImageResponse | None:
    if response.status_code == 201:
        response_201 = UploadFirmwareImageResponse.from_dict(response.json())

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
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | QuotaError | UploadFirmwareImageResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UploadFirmwareImageRequestFormData,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | UploadFirmwareImageResponse]:
    """Upload a firmware image

     Org admin. Multipart: `file` (at most 512 KB), `name`, `version`, and `deviceTypeId`, the
    LoRaWAN or IP device type it is built for, one the organization may use (404 otherwise). The image
    is
    only ever deployed to devices of that type. An IP type's image (at most 4 MB) is a signed MCUboot
    image with `firmwareJson`, its build's `{version, package, keyhash}`, each checked against the image
    (400 when they disagree) and its key against the type's firmware keys (409 when not accepted); its
    version is the image header's. The same bytes twice is 409 naming the first. At most 20 images and
    20 MB per organization
    (409, `resource` `firmware_images` or `firmware_bytes`). Never served back.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (UploadFirmwareImageRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | UploadFirmwareImageResponse]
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
    body: UploadFirmwareImageRequestFormData,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | UploadFirmwareImageResponse | None:
    """Upload a firmware image

     Org admin. Multipart: `file` (at most 512 KB), `name`, `version`, and `deviceTypeId`, the
    LoRaWAN or IP device type it is built for, one the organization may use (404 otherwise). The image
    is
    only ever deployed to devices of that type. An IP type's image (at most 4 MB) is a signed MCUboot
    image with `firmwareJson`, its build's `{version, package, keyhash}`, each checked against the image
    (400 when they disagree) and its key against the type's firmware keys (409 when not accepted); its
    version is the image header's. The same bytes twice is 409 naming the first. At most 20 images and
    20 MB per organization
    (409, `resource` `firmware_images` or `firmware_bytes`). Never served back.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (UploadFirmwareImageRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | UploadFirmwareImageResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UploadFirmwareImageRequestFormData,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | UploadFirmwareImageResponse]:
    """Upload a firmware image

     Org admin. Multipart: `file` (at most 512 KB), `name`, `version`, and `deviceTypeId`, the
    LoRaWAN or IP device type it is built for, one the organization may use (404 otherwise). The image
    is
    only ever deployed to devices of that type. An IP type's image (at most 4 MB) is a signed MCUboot
    image with `firmwareJson`, its build's `{version, package, keyhash}`, each checked against the image
    (400 when they disagree) and its key against the type's firmware keys (409 when not accepted); its
    version is the image header's. The same bytes twice is 409 naming the first. At most 20 images and
    20 MB per organization
    (409, `resource` `firmware_images` or `firmware_bytes`). Never served back.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (UploadFirmwareImageRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | UploadFirmwareImageResponse]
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
    body: UploadFirmwareImageRequestFormData,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | UploadFirmwareImageResponse | None:
    """Upload a firmware image

     Org admin. Multipart: `file` (at most 512 KB), `name`, `version`, and `deviceTypeId`, the
    LoRaWAN or IP device type it is built for, one the organization may use (404 otherwise). The image
    is
    only ever deployed to devices of that type. An IP type's image (at most 4 MB) is a signed MCUboot
    image with `firmwareJson`, its build's `{version, package, keyhash}`, each checked against the image
    (400 when they disagree) and its key against the type's firmware keys (409 when not accepted); its
    version is the image header's. The same bytes twice is 409 naming the first. At most 20 images and
    20 MB per organization
    (409, `resource` `firmware_images` or `firmware_bytes`). Never served back.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (UploadFirmwareImageRequestFormData):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | UploadFirmwareImageResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
