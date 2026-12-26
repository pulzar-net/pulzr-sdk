from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...models.set_device_key_request import SetDeviceKeyRequest
from ...models.set_device_key_response import SetDeviceKeyResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    body: SetDeviceKeyRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/provisioning/devices/{dev_eui}/key".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | QuotaError | SetDeviceKeyResponse | None:
    if response.status_code == 200:
        response_200 = SetDeviceKeyResponse.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | QuotaError | SetDeviceKeyResponse]:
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
    body: SetDeviceKeyRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | SetDeviceKeyResponse]:
    """Keep a Bluetooth device's key

     Org admin. The 16-byte per-device key (an S7 sensor's device key) and
    the device's own id. Sealed at rest, write-only: only the codec that
    authenticates to the device reads it, for firmware updates and settings.
    A Bluetooth device only (409 otherwise).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | SetDeviceKeyResponse]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetDeviceKeyRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | SetDeviceKeyResponse | None:
    """Keep a Bluetooth device's key

     Org admin. The 16-byte per-device key (an S7 sensor's device key) and
    the device's own id. Sealed at rest, write-only: only the codec that
    authenticates to the device reads it, for firmware updates and settings.
    A Bluetooth device only (409 otherwise).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | SetDeviceKeyResponse
    """

    return sync_detailed(
        dev_eui=dev_eui,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetDeviceKeyRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | QuotaError | SetDeviceKeyResponse]:
    """Keep a Bluetooth device's key

     Org admin. The 16-byte per-device key (an S7 sensor's device key) and
    the device's own id. Sealed at rest, write-only: only the codec that
    authenticates to the device reads it, for firmware updates and settings.
    A Bluetooth device only (409 otherwise).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | QuotaError | SetDeviceKeyResponse]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetDeviceKeyRequest,
    x_active_org: str | Unset = UNSET,
) -> Error | QuotaError | SetDeviceKeyResponse | None:
    """Keep a Bluetooth device's key

     Org admin. The 16-byte per-device key (an S7 sensor's device key) and
    the device's own id. Sealed at rest, write-only: only the codec that
    authenticates to the device reads it, for firmware updates and settings.
    A Bluetooth device only (409 otherwise).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (SetDeviceKeyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | QuotaError | SetDeviceKeyResponse
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
