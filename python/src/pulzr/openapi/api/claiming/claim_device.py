from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.claim_device_request import ClaimDeviceRequest
from ...models.claim_device_response import ClaimDeviceResponse
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ClaimDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/devices/claim",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ClaimDeviceResponse | Error | QuotaError | None:
    if response.status_code == 201:
        response_201 = ClaimDeviceResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = QuotaError.from_dict(response.json())

        return response_409

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ClaimDeviceResponse | Error | QuotaError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ClaimDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[ClaimDeviceResponse | Error | QuotaError]:
    """Claim a device with the claim code on its label

     Registers a device from the registry into this organization with the
    keys its owner of record supplied; the keys are never returned. Send
    the label's TR005 QR text as `qr` (its `O` extension is the claim
    code), or `devEui` and `claimCode`. Without `deviceProfile`, the
    organization's profile for the device's type is used. Wrong codes
    are counted: five for one device in an hour, thirty for the
    organization, and fifty for one device across every organization in
    a day, after which claiming answers 429 with Retry-After. Emits
    `device.created` and `device.claimed`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ClaimDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClaimDeviceResponse | Error | QuotaError]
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
    body: ClaimDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> ClaimDeviceResponse | Error | QuotaError | None:
    """Claim a device with the claim code on its label

     Registers a device from the registry into this organization with the
    keys its owner of record supplied; the keys are never returned. Send
    the label's TR005 QR text as `qr` (its `O` extension is the claim
    code), or `devEui` and `claimCode`. Without `deviceProfile`, the
    organization's profile for the device's type is used. Wrong codes
    are counted: five for one device in an hour, thirty for the
    organization, and fifty for one device across every organization in
    a day, after which claiming answers 429 with Retry-After. Emits
    `device.created` and `device.claimed`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ClaimDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClaimDeviceResponse | Error | QuotaError
    """

    return sync_detailed(
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ClaimDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[ClaimDeviceResponse | Error | QuotaError]:
    """Claim a device with the claim code on its label

     Registers a device from the registry into this organization with the
    keys its owner of record supplied; the keys are never returned. Send
    the label's TR005 QR text as `qr` (its `O` extension is the claim
    code), or `devEui` and `claimCode`. Without `deviceProfile`, the
    organization's profile for the device's type is used. Wrong codes
    are counted: five for one device in an hour, thirty for the
    organization, and fifty for one device across every organization in
    a day, after which claiming answers 429 with Retry-After. Emits
    `device.created` and `device.claimed`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ClaimDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClaimDeviceResponse | Error | QuotaError]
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
    body: ClaimDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> ClaimDeviceResponse | Error | QuotaError | None:
    """Claim a device with the claim code on its label

     Registers a device from the registry into this organization with the
    keys its owner of record supplied; the keys are never returned. Send
    the label's TR005 QR text as `qr` (its `O` extension is the claim
    code), or `devEui` and `claimCode`. Without `deviceProfile`, the
    organization's profile for the device's type is used. Wrong codes
    are counted: five for one device in an hour, thirty for the
    organization, and fifty for one device across every organization in
    a day, after which claiming answers 429 with Retry-After. Emits
    `device.created` and `device.claimed`.

    Args:
        x_active_org (str | Unset):  Example: usc.
        body (ClaimDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClaimDeviceResponse | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
