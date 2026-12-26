from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.decommission_device_response import DecommissionDeviceResponse
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/provisioning/devices/{dev_eui}".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DecommissionDeviceResponse | Error | QuotaError | None:
    if response.status_code == 200:
        response_200 = DecommissionDeviceResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DecommissionDeviceResponse | Error | QuotaError]:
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
    x_active_org: str | Unset = UNSET,
) -> Response[DecommissionDeviceResponse | Error | QuotaError]:
    """Remove a device

     Org admin. Deletes the LNS record (LoRaWAN) or the beacon. Stored
    uplinks are kept. Succeeds with `removed: false` when the device is
    already gone.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DecommissionDeviceResponse | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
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
    x_active_org: str | Unset = UNSET,
) -> DecommissionDeviceResponse | Error | QuotaError | None:
    """Remove a device

     Org admin. Deletes the LNS record (LoRaWAN) or the beacon. Stored
    uplinks are kept. Succeeds with `removed: false` when the device is
    already gone.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DecommissionDeviceResponse | Error | QuotaError
    """

    return sync_detailed(
        dev_eui=dev_eui,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[DecommissionDeviceResponse | Error | QuotaError]:
    """Remove a device

     Org admin. Deletes the LNS record (LoRaWAN) or the beacon. Stored
    uplinks are kept. Succeeds with `removed: false` when the device is
    already gone.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DecommissionDeviceResponse | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        dev_eui=dev_eui,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dev_eui: str,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> DecommissionDeviceResponse | Error | QuotaError | None:
    """Remove a device

     Org admin. Deletes the LNS record (LoRaWAN) or the beacon. Stored
    uplinks are kept. Succeeds with `removed: false` when the device is
    already gone.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DecommissionDeviceResponse | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
