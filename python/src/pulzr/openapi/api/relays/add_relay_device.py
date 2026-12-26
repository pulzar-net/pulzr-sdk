from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_relay_device_request import AddRelayDeviceRequest
from ...models.added import Added
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    relay_eui: str,
    *,
    body: AddRelayDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/relays/{relay_eui}/devices".format(
            relay_eui=quote(str(relay_eui), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Added | Error | None:
    if response.status_code == 201:
        response_201 = Added.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Added | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    relay_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddRelayDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Added | Error]:
    """Serve a device through a relay

     Both must be the organization's. The LNS refuses a relay whose profile is not
    a relay, a device in another application, and a relay behind a relay.

    Args:
        relay_eui (str):  Example: 0016c001ff100001.
        x_active_org (str | Unset):  Example: usc.
        body (AddRelayDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Added | Error]
    """

    kwargs = _get_kwargs(
        relay_eui=relay_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    relay_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddRelayDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Added | Error | None:
    """Serve a device through a relay

     Both must be the organization's. The LNS refuses a relay whose profile is not
    a relay, a device in another application, and a relay behind a relay.

    Args:
        relay_eui (str):  Example: 0016c001ff100001.
        x_active_org (str | Unset):  Example: usc.
        body (AddRelayDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Added | Error
    """

    return sync_detailed(
        relay_eui=relay_eui,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    relay_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddRelayDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Response[Added | Error]:
    """Serve a device through a relay

     Both must be the organization's. The LNS refuses a relay whose profile is not
    a relay, a device in another application, and a relay behind a relay.

    Args:
        relay_eui (str):  Example: 0016c001ff100001.
        x_active_org (str | Unset):  Example: usc.
        body (AddRelayDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Added | Error]
    """

    kwargs = _get_kwargs(
        relay_eui=relay_eui,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    relay_eui: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddRelayDeviceRequest,
    x_active_org: str | Unset = UNSET,
) -> Added | Error | None:
    """Serve a device through a relay

     Both must be the organization's. The LNS refuses a relay whose profile is not
    a relay, a device in another application, and a relay behind a relay.

    Args:
        relay_eui (str):  Example: 0016c001ff100001.
        x_active_org (str | Unset):  Example: usc.
        body (AddRelayDeviceRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Added | Error
    """

    return (
        await asyncio_detailed(
            relay_eui=relay_eui,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
