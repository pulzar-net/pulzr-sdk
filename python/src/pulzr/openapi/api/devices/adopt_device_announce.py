from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.adopt_device_announce_request import AdoptDeviceAnnounceRequest
from ...models.adopt_device_announce_response import AdoptDeviceAnnounceResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    mac: str,
    *,
    body: AdoptDeviceAnnounceRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/ip-devices/announces/{mac}/adopt".format(
            mac=quote(str(mac), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AdoptDeviceAnnounceResponse | Any | Error | None:
    if response.status_code == 201:
        response_201 = AdoptDeviceAnnounceResponse.from_dict(response.json())

        return response_201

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

    if response.status_code == 504:
        response_504 = cast(Any, None)
        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AdoptDeviceAnnounceResponse | Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdoptDeviceAnnounceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AdoptDeviceAnnounceResponse | Any | Error]:
    """Adopt a device that announced itself

     Enrolls it into an application as a typed code would: the gateway hands over the device's
    certificate request, Pulzr signs it, and the gateway gives the device the answer on its next
    announce. Application owners and org admins.

    Args:
        mac (str):
        x_active_org (str | Unset):  Example: usc.
        body (AdoptDeviceAnnounceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdoptDeviceAnnounceResponse | Any | Error]
    """

    kwargs = _get_kwargs(
        mac=mac,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdoptDeviceAnnounceRequest,
    x_active_org: str | Unset = UNSET,
) -> AdoptDeviceAnnounceResponse | Any | Error | None:
    """Adopt a device that announced itself

     Enrolls it into an application as a typed code would: the gateway hands over the device's
    certificate request, Pulzr signs it, and the gateway gives the device the answer on its next
    announce. Application owners and org admins.

    Args:
        mac (str):
        x_active_org (str | Unset):  Example: usc.
        body (AdoptDeviceAnnounceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdoptDeviceAnnounceResponse | Any | Error
    """

    return sync_detailed(
        mac=mac,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdoptDeviceAnnounceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[AdoptDeviceAnnounceResponse | Any | Error]:
    """Adopt a device that announced itself

     Enrolls it into an application as a typed code would: the gateway hands over the device's
    certificate request, Pulzr signs it, and the gateway gives the device the answer on its next
    announce. Application owners and org admins.

    Args:
        mac (str):
        x_active_org (str | Unset):  Example: usc.
        body (AdoptDeviceAnnounceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdoptDeviceAnnounceResponse | Any | Error]
    """

    kwargs = _get_kwargs(
        mac=mac,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    mac: str,
    *,
    client: AuthenticatedClient | Client,
    body: AdoptDeviceAnnounceRequest,
    x_active_org: str | Unset = UNSET,
) -> AdoptDeviceAnnounceResponse | Any | Error | None:
    """Adopt a device that announced itself

     Enrolls it into an application as a typed code would: the gateway hands over the device's
    certificate request, Pulzr signs it, and the gateway gives the device the answer on its next
    announce. Application owners and org admins.

    Args:
        mac (str):
        x_active_org (str | Unset):  Example: usc.
        body (AdoptDeviceAnnounceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdoptDeviceAnnounceResponse | Any | Error
    """

    return (
        await asyncio_detailed(
            mac=mac,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
