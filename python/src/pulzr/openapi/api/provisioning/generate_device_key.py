from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.generate_device_key_request import GenerateDeviceKeyRequest
from ...models.generate_device_key_response import GenerateDeviceKeyResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    body: GenerateDeviceKeyRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/provisioning/devices/{dev_eui}/key/generate".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | GenerateDeviceKeyResponse | None:
    if response.status_code == 201:
        response_201 = GenerateDeviceKeyResponse.from_dict(response.json())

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
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | GenerateDeviceKeyResponse]:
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
    body: GenerateDeviceKeyRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | Error | GenerateDeviceKeyResponse]:
    """Generate a new key for a Bluetooth device

     Application owner. Sixteen random bytes, kept sealed beside the key the
    device has now (it takes a new key only wrapped under its current one) until the
    codec command that sets it reports the device has it. The key is in this answer
    once. With no key kept, the device is taken to be unprovisioned (the all-zero key);
    its ID comes from deviceId, the kept key, or its own adverts (409 when none).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (GenerateDeviceKeyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GenerateDeviceKeyResponse]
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
    body: GenerateDeviceKeyRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | GenerateDeviceKeyResponse | None:
    """Generate a new key for a Bluetooth device

     Application owner. Sixteen random bytes, kept sealed beside the key the
    device has now (it takes a new key only wrapped under its current one) until the
    codec command that sets it reports the device has it. The key is in this answer
    once. With no key kept, the device is taken to be unprovisioned (the all-zero key);
    its ID comes from deviceId, the kept key, or its own adverts (409 when none).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (GenerateDeviceKeyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GenerateDeviceKeyResponse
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
    body: GenerateDeviceKeyRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Any | Error | GenerateDeviceKeyResponse]:
    """Generate a new key for a Bluetooth device

     Application owner. Sixteen random bytes, kept sealed beside the key the
    device has now (it takes a new key only wrapped under its current one) until the
    codec command that sets it reports the device has it. The key is in this answer
    once. With no key kept, the device is taken to be unprovisioned (the all-zero key);
    its ID comes from deviceId, the kept key, or its own adverts (409 when none).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (GenerateDeviceKeyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | GenerateDeviceKeyResponse]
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
    body: GenerateDeviceKeyRequest | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Any | Error | GenerateDeviceKeyResponse | None:
    """Generate a new key for a Bluetooth device

     Application owner. Sixteen random bytes, kept sealed beside the key the
    device has now (it takes a new key only wrapped under its current one) until the
    codec command that sets it reports the device has it. The key is in this answer
    once. With no key kept, the device is taken to be unprovisioned (the all-zero key);
    its ID comes from deviceId, the kept key, or its own adverts (409 when none).

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (GenerateDeviceKeyRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | GenerateDeviceKeyResponse
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
