from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.set_device_type_firmware_keys_request import (
    SetDeviceTypeFirmwareKeysRequest,
)
from ...models.set_device_type_firmware_keys_response import (
    SetDeviceTypeFirmwareKeysResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_type_id: UUID,
    *,
    body: SetDeviceTypeFirmwareKeysRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/device-types/{device_type_id}/firmware-keys".format(
            device_type_id=quote(str(device_type_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SetDeviceTypeFirmwareKeysResponse | None:
    if response.status_code == 200:
        response_200 = SetDeviceTypeFirmwareKeysResponse.from_dict(response.json())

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
) -> Response[Error | SetDeviceTypeFirmwareKeysResponse]:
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
    body: SetDeviceTypeFirmwareKeysRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SetDeviceTypeFirmwareKeysResponse]:
    """Set the signing keys an IP type accepts

     Every public key the type accepts, as PEM (`imgtool getpub -k <key.pem> -e pem`): ECDSA P-256,
    Ed25519, RSA-2048 or RSA-3072. Each image's signature is verified with them at upload and again
    before every offer, as MCUboot verifies it on the device; an image signed by any other key is
    refused and not offered. A key's hash is not taken: it is public. Replaces the list. Org admins.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceTypeFirmwareKeysRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetDeviceTypeFirmwareKeysResponse]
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
    body: SetDeviceTypeFirmwareKeysRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | SetDeviceTypeFirmwareKeysResponse | None:
    """Set the signing keys an IP type accepts

     Every public key the type accepts, as PEM (`imgtool getpub -k <key.pem> -e pem`): ECDSA P-256,
    Ed25519, RSA-2048 or RSA-3072. Each image's signature is verified with them at upload and again
    before every offer, as MCUboot verifies it on the device; an image signed by any other key is
    refused and not offered. A key's hash is not taken: it is public. Replaces the list. Org admins.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceTypeFirmwareKeysRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetDeviceTypeFirmwareKeysResponse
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
    body: SetDeviceTypeFirmwareKeysRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | SetDeviceTypeFirmwareKeysResponse]:
    """Set the signing keys an IP type accepts

     Every public key the type accepts, as PEM (`imgtool getpub -k <key.pem> -e pem`): ECDSA P-256,
    Ed25519, RSA-2048 or RSA-3072. Each image's signature is verified with them at upload and again
    before every offer, as MCUboot verifies it on the device; an image signed by any other key is
    refused and not offered. A key's hash is not taken: it is public. Replaces the list. Org admins.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceTypeFirmwareKeysRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetDeviceTypeFirmwareKeysResponse]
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
    body: SetDeviceTypeFirmwareKeysRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | SetDeviceTypeFirmwareKeysResponse | None:
    """Set the signing keys an IP type accepts

     Every public key the type accepts, as PEM (`imgtool getpub -k <key.pem> -e pem`): ECDSA P-256,
    Ed25519, RSA-2048 or RSA-3072. Each image's signature is verified with them at upload and again
    before every offer, as MCUboot verifies it on the device; an image signed by any other key is
    refused and not offered. A key's hash is not taken: it is public. Replaces the list. Org admins.

    Args:
        device_type_id (UUID):  Example: 3f1c2a9e-5b7d-4e2a-9c1f-8a6b0d2e4f71.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceTypeFirmwareKeysRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetDeviceTypeFirmwareKeysResponse
    """

    return (
        await asyncio_detailed(
            device_type_id=device_type_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
