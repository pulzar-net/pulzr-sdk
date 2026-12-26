from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application_traffic import ApplicationTraffic
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    application_id: UUID,
    *,
    hours: int | Unset = 24,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["hours"] = hours

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/data/applications/{application_id}/traffic".format(
            application_id=quote(str(application_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApplicationTraffic | Error | None:
    if response.status_code == 200:
        response_200 = ApplicationTraffic.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ApplicationTraffic | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    hours: int | Unset = 24,
    x_active_org: str | Unset = UNSET,
) -> Response[ApplicationTraffic | Error]:
    """Uplinks per device and per frame kind

     Noisiest device first. `kinds` groups frames by the codec's `type`
    field; a join frame is `join` or `join failed`. A frame whose codec names
    no type (every IP device's) is the quantity it carried, `mixed` for
    several, or `other` for none.

    Args:
        application_id (UUID):  Example: 3f6c2a8e-6d1b-4c55-9a7e-0b1d2c3e4f50.
        hours (int | Unset):  Default: 24.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationTraffic | Error]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        hours=hours,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    hours: int | Unset = 24,
    x_active_org: str | Unset = UNSET,
) -> ApplicationTraffic | Error | None:
    """Uplinks per device and per frame kind

     Noisiest device first. `kinds` groups frames by the codec's `type`
    field; a join frame is `join` or `join failed`. A frame whose codec names
    no type (every IP device's) is the quantity it carried, `mixed` for
    several, or `other` for none.

    Args:
        application_id (UUID):  Example: 3f6c2a8e-6d1b-4c55-9a7e-0b1d2c3e4f50.
        hours (int | Unset):  Default: 24.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationTraffic | Error
    """

    return sync_detailed(
        application_id=application_id,
        client=client,
        hours=hours,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    hours: int | Unset = 24,
    x_active_org: str | Unset = UNSET,
) -> Response[ApplicationTraffic | Error]:
    """Uplinks per device and per frame kind

     Noisiest device first. `kinds` groups frames by the codec's `type`
    field; a join frame is `join` or `join failed`. A frame whose codec names
    no type (every IP device's) is the quantity it carried, `mixed` for
    several, or `other` for none.

    Args:
        application_id (UUID):  Example: 3f6c2a8e-6d1b-4c55-9a7e-0b1d2c3e4f50.
        hours (int | Unset):  Default: 24.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationTraffic | Error]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        hours=hours,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    application_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    hours: int | Unset = 24,
    x_active_org: str | Unset = UNSET,
) -> ApplicationTraffic | Error | None:
    """Uplinks per device and per frame kind

     Noisiest device first. `kinds` groups frames by the codec's `type`
    field; a join frame is `join` or `join failed`. A frame whose codec names
    no type (every IP device's) is the quantity it carried, `mixed` for
    several, or `other` for none.

    Args:
        application_id (UUID):  Example: 3f6c2a8e-6d1b-4c55-9a7e-0b1d2c3e4f50.
        hours (int | Unset):  Default: 24.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationTraffic | Error
    """

    return (
        await asyncio_detailed(
            application_id=application_id,
            client=client,
            hours=hours,
            x_active_org=x_active_org,
        )
    ).parsed
