from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.count_devices_by_type_response import CountDevicesByTypeResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/device-types/device-counts",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CountDevicesByTypeResponse | Error | None:
    if response.status_code == 200:
        response_200 = CountDevicesByTypeResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CountDevicesByTypeResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[CountDevicesByTypeResponse | Error]:
    """Devices reporting, by type

     How many devices of each type sent an uplink in the last 30 days: this organization's, and for a
    type it owns, every organization's that uses it. A type with none is left out. A key limited to some
    applications counts their devices only.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CountDevicesByTypeResponse | Error]
    """

    kwargs = _get_kwargs(
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> CountDevicesByTypeResponse | Error | None:
    """Devices reporting, by type

     How many devices of each type sent an uplink in the last 30 days: this organization's, and for a
    type it owns, every organization's that uses it. A type with none is left out. A key limited to some
    applications counts their devices only.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CountDevicesByTypeResponse | Error
    """

    return sync_detailed(
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[CountDevicesByTypeResponse | Error]:
    """Devices reporting, by type

     How many devices of each type sent an uplink in the last 30 days: this organization's, and for a
    type it owns, every organization's that uses it. A type with none is left out. A key limited to some
    applications counts their devices only.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CountDevicesByTypeResponse | Error]
    """

    kwargs = _get_kwargs(
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> CountDevicesByTypeResponse | Error | None:
    """Devices reporting, by type

     How many devices of each type sent an uplink in the last 30 days: this organization's, and for a
    type it owns, every organization's that uses it. A type with none is left out. A key limited to some
    applications counts their devices only.

    Args:
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CountDevicesByTypeResponse | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
