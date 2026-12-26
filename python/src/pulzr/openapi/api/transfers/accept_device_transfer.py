from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.accept_device_transfer_request import AcceptDeviceTransferRequest
from ...models.accept_device_transfer_response_502 import (
    AcceptDeviceTransferResponse502,
)
from ...models.device_transfer import DeviceTransfer
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    transfer_id: UUID,
    *,
    body: AcceptDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/device-transfers/{transfer_id}/accept".format(
            transfer_id=quote(str(transfer_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError | None:
    if response.status_code == 200:
        response_200 = DeviceTransfer.from_dict(response.json())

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

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    if response.status_code == 502:
        response_502 = AcceptDeviceTransferResponse502.from_dict(response.json())

        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    transfer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError]:
    """Accept an offer; the devices move into this organization

     Org admin of the recipient. `confirm` repeats the offer's `confirm`.
    Each device's LNS record moves with its keys, session and frame
    counters, so nothing rejoins. Without `application`, an application
    of the source's name is used or made; `profiles` maps a source
    profile id to one of this organization's, and an unmapped profile is
    matched by name or copied. If the LNS refuses a device, every device
    already moved is put back and the offer stays open (502). If one
    cannot be put back, the transfer is `failed` and its device's
    `outcome` is `stranded`.

    Args:
        transfer_id (UUID):  Example: 9d3c1a7e-5f2b-4c8d-a1e0-7b6f5d4c3b2a.
        x_active_org (str | Unset):  Example: usc.
        body (AcceptDeviceTransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        transfer_id=transfer_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    transfer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError | None:
    """Accept an offer; the devices move into this organization

     Org admin of the recipient. `confirm` repeats the offer's `confirm`.
    Each device's LNS record moves with its keys, session and frame
    counters, so nothing rejoins. Without `application`, an application
    of the source's name is used or made; `profiles` maps a source
    profile id to one of this organization's, and an unmapped profile is
    matched by name or copied. If the LNS refuses a device, every device
    already moved is put back and the offer stays open (502). If one
    cannot be put back, the transfer is `failed` and its device's
    `outcome` is `stranded`.

    Args:
        transfer_id (UUID):  Example: 9d3c1a7e-5f2b-4c8d-a1e0-7b6f5d4c3b2a.
        x_active_org (str | Unset):  Example: usc.
        body (AcceptDeviceTransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError
    """

    return sync_detailed(
        transfer_id=transfer_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    transfer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError]:
    """Accept an offer; the devices move into this organization

     Org admin of the recipient. `confirm` repeats the offer's `confirm`.
    Each device's LNS record moves with its keys, session and frame
    counters, so nothing rejoins. Without `application`, an application
    of the source's name is used or made; `profiles` maps a source
    profile id to one of this organization's, and an unmapped profile is
    matched by name or copied. If the LNS refuses a device, every device
    already moved is put back and the offer stays open (502). If one
    cannot be put back, the transfer is `failed` and its device's
    `outcome` is `stranded`.

    Args:
        transfer_id (UUID):  Example: 9d3c1a7e-5f2b-4c8d-a1e0-7b6f5d4c3b2a.
        x_active_org (str | Unset):  Example: usc.
        body (AcceptDeviceTransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError]
    """

    kwargs = _get_kwargs(
        transfer_id=transfer_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    transfer_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptDeviceTransferRequest,
    x_active_org: str | Unset = UNSET,
) -> AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError | None:
    """Accept an offer; the devices move into this organization

     Org admin of the recipient. `confirm` repeats the offer's `confirm`.
    Each device's LNS record moves with its keys, session and frame
    counters, so nothing rejoins. Without `application`, an application
    of the source's name is used or made; `profiles` maps a source
    profile id to one of this organization's, and an unmapped profile is
    matched by name or copied. If the LNS refuses a device, every device
    already moved is put back and the offer stays open (502). If one
    cannot be put back, the transfer is `failed` and its device's
    `outcome` is `stranded`.

    Args:
        transfer_id (UUID):  Example: 9d3c1a7e-5f2b-4c8d-a1e0-7b6f5d4c3b2a.
        x_active_org (str | Unset):  Example: usc.
        body (AcceptDeviceTransferRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AcceptDeviceTransferResponse502 | DeviceTransfer | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            transfer_id=transfer_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
