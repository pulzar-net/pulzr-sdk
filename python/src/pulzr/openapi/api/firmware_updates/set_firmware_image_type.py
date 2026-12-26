from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_firmware_image_response import GetFirmwareImageResponse
from ...models.quota_error import QuotaError
from ...models.set_firmware_image_type_request import SetFirmwareImageTypeRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    image_id: UUID,
    *,
    body: SetFirmwareImageTypeRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/firmware/images/{image_id}".format(
            image_id=quote(str(image_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | GetFirmwareImageResponse | QuotaError | None:
    if response.status_code == 200:
        response_200 = GetFirmwareImageResponse.from_dict(response.json())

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
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | GetFirmwareImageResponse | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetFirmwareImageTypeRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetFirmwareImageResponse | QuotaError]:
    """Set the device type an image is built for

     Org admin. On an image with no type, or one no deployment has used; a deployment's image keeps
    the type it was sent as (409). The type is one the organization may use (404 otherwise), and
    LoRaWAN.

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        x_active_org (str | Unset):  Example: usc.
        body (SetFirmwareImageTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetFirmwareImageResponse | QuotaError]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetFirmwareImageTypeRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GetFirmwareImageResponse | QuotaError | None:
    """Set the device type an image is built for

     Org admin. On an image with no type, or one no deployment has used; a deployment's image keeps
    the type it was sent as (409). The type is one the organization may use (404 otherwise), and
    LoRaWAN.

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        x_active_org (str | Unset):  Example: usc.
        body (SetFirmwareImageTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetFirmwareImageResponse | QuotaError
    """

    return sync_detailed(
        image_id=image_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetFirmwareImageTypeRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | GetFirmwareImageResponse | QuotaError]:
    """Set the device type an image is built for

     Org admin. On an image with no type, or one no deployment has used; a deployment's image keeps
    the type it was sent as (409). The type is one the organization may use (404 otherwise), and
    LoRaWAN.

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        x_active_org (str | Unset):  Example: usc.
        body (SetFirmwareImageTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetFirmwareImageResponse | QuotaError]
    """

    kwargs = _get_kwargs(
        image_id=image_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    image_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: SetFirmwareImageTypeRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | GetFirmwareImageResponse | QuotaError | None:
    """Set the device type an image is built for

     Org admin. On an image with no type, or one no deployment has used; a deployment's image keeps
    the type it was sent as (409). The type is one the organization may use (404 otherwise), and
    LoRaWAN.

    Args:
        image_id (UUID):  Example: 5b9e7c1a-2d3f-4e5a-8b6c-7d8e9f0a1b2c.
        x_active_org (str | Unset):  Example: usc.
        body (SetFirmwareImageTypeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetFirmwareImageResponse | QuotaError
    """

    return (
        await asyncio_detailed(
            image_id=image_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
