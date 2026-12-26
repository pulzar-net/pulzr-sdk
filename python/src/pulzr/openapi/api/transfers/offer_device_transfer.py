from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_transfer import DeviceTransfer
from ...models.error import Error
from ...models.offer_device_transfer_request import OfferDeviceTransferRequest
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: OfferDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/device-transfers",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeviceTransfer | Error | QuotaError | None:
    if response.status_code == 201:
        response_201 = DeviceTransfer.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeviceTransfer | Error | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OfferDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceTransfer | Error | QuotaError]:
    """Offer a device, selected devices, or an application's devices, to another organization

     Org admin. `devEui`, `devEuis` (up to 500, as selected in a device
    list) or `application`; `toOrg` is the recipient's alias; `confirm`
    repeats the DevEUI, `<n> devices`, or the application's name.
    Nothing moves until an admin of the recipient accepts. The device
    list is fixed when the offer is made. Simulated devices and devices
    on a gateway's bus cannot be offered. Selected devices from one
    application land in the recipient's application of that name.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (OfferDeviceTransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceTransfer | Error | QuotaError]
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
    body: OfferDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceTransfer | Error | QuotaError | None:
    """Offer a device, selected devices, or an application's devices, to another organization

     Org admin. `devEui`, `devEuis` (up to 500, as selected in a device
    list) or `application`; `toOrg` is the recipient's alias; `confirm`
    repeats the DevEUI, `<n> devices`, or the application's name.
    Nothing moves until an admin of the recipient accepts. The device
    list is fixed when the offer is made. Simulated devices and devices
    on a gateway's bus cannot be offered. Selected devices from one
    application land in the recipient's application of that name.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (OfferDeviceTransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceTransfer | Error | QuotaError
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OfferDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[DeviceTransfer | Error | QuotaError]:
    """Offer a device, selected devices, or an application's devices, to another organization

     Org admin. `devEui`, `devEuis` (up to 500, as selected in a device
    list) or `application`; `toOrg` is the recipient's alias; `confirm`
    repeats the DevEUI, `<n> devices`, or the application's name.
    Nothing moves until an admin of the recipient accepts. The device
    list is fixed when the offer is made. Simulated devices and devices
    on a gateway's bus cannot be offered. Selected devices from one
    application land in the recipient's application of that name.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (OfferDeviceTransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceTransfer | Error | QuotaError]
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
    body: OfferDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> DeviceTransfer | Error | QuotaError | None:
    """Offer a device, selected devices, or an application's devices, to another organization

     Org admin. `devEui`, `devEuis` (up to 500, as selected in a device
    list) or `application`; `toOrg` is the recipient's alias; `confirm`
    repeats the DevEUI, `<n> devices`, or the application's name.
    Nothing moves until an admin of the recipient accepts. The device
    list is fixed when the offer is made. Simulated devices and devices
    on a gateway's bus cannot be offered. Selected devices from one
    application land in the recipient's application of that name.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (OfferDeviceTransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceTransfer | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
