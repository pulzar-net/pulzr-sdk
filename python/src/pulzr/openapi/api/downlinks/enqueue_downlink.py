from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.downlink_request import DownlinkRequest
from ...models.enqueue_downlink_response import EnqueueDownlinkResponse
from ...models.error import Error
from ...models.quota_error import QuotaError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dev_eui: str,
    *,
    body: DownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/devices/{dev_eui}/downlinks".format(
            dev_eui=quote(str(dev_eui), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnqueueDownlinkResponse | Error | QuotaError | None:
    if response.status_code == 201:
        response_201 = EnqueueDownlinkResponse.from_dict(response.json())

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
) -> Response[EnqueueDownlinkResponse | Error | QuotaError]:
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
    body: DownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[EnqueueDownlinkResponse | Error | QuotaError]:
    """Queue a downlink

     The application's owners and org admins send anything. An operator sends only a frame, or an object
    the codec encodes to a frame, that is a command they may send: it is queued and recorded as that
    command, and the answer names it. A key's owner must hold the role. Exactly one of `data` (base64,
    at most 242 bytes decoded) or `object`
    (JSON the device profile's codec encodes). `fPort` 1 to 223. The
    device must be in the org's tenant (403).
    Sent at the device's next receive window, which for a sensor on a
    long interval may be hours away.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (DownlinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnqueueDownlinkResponse | Error | QuotaError]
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
    body: DownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> EnqueueDownlinkResponse | Error | QuotaError | None:
    """Queue a downlink

     The application's owners and org admins send anything. An operator sends only a frame, or an object
    the codec encodes to a frame, that is a command they may send: it is queued and recorded as that
    command, and the answer names it. A key's owner must hold the role. Exactly one of `data` (base64,
    at most 242 bytes decoded) or `object`
    (JSON the device profile's codec encodes). `fPort` 1 to 223. The
    device must be in the org's tenant (403).
    Sent at the device's next receive window, which for a sensor on a
    long interval may be hours away.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (DownlinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnqueueDownlinkResponse | Error | QuotaError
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
    body: DownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[EnqueueDownlinkResponse | Error | QuotaError]:
    """Queue a downlink

     The application's owners and org admins send anything. An operator sends only a frame, or an object
    the codec encodes to a frame, that is a command they may send: it is queued and recorded as that
    command, and the answer names it. A key's owner must hold the role. Exactly one of `data` (base64,
    at most 242 bytes decoded) or `object`
    (JSON the device profile's codec encodes). `fPort` 1 to 223. The
    device must be in the org's tenant (403).
    Sent at the device's next receive window, which for a sensor on a
    long interval may be hours away.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (DownlinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnqueueDownlinkResponse | Error | QuotaError]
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
    body: DownlinkRequest,
    x_active_org: str | Unset = UNSET,
) -> EnqueueDownlinkResponse | Error | QuotaError | None:
    """Queue a downlink

     The application's owners and org admins send anything. An operator sends only a frame, or an object
    the codec encodes to a frame, that is a command they may send: it is queued and recorded as that
    command, and the answer names it. A key's owner must hold the role. Exactly one of `data` (base64,
    at most 242 bytes decoded) or `object`
    (JSON the device profile's codec encodes). `fPort` 1 to 223. The
    device must be in the org's tenant (403).
    Sent at the device's next receive window, which for a sensor on a
    long interval may be hours away.

    Args:
        dev_eui (str):  Example: a84041000181c061.
        x_active_org (str | Unset):  Example: usc.
        body (DownlinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnqueueDownlinkResponse | Error | QuotaError
    """

    return (
        await asyncio_detailed(
            dev_eui=dev_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
