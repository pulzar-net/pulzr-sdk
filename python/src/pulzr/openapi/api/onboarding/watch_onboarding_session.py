from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    session_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/onboarding/sessions/{session_id}/watch".format(
            session_id=quote(str(session_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | str | None:
    if response.status_code == 200:
        response_200 = response.text
        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Follow a session live

     Server-Sent Events, polled every 2 s, for up to an hour; reconnect after `end`. Joins and uplinks
    since
    registration are replayed on connect.

    | event | data |
    |---|---|
    | `session` | the whole session object, whenever it changes |
    | `join` | `{devEui, time}` |
    | `uplink` | `{devEui, time, fPort, seq, rssi, snr, data, readings}`; `data` is the decoder's
    output, `readings` the canonical readings `[{quantity, channel, value, unit, field}]` |
    | `first_uplink` | `{devEui, time, secondsToFirstUplink}`, once |
    | `end` | `{reason}`: `failed`, `abandoned`, `live` (five minutes after the session went live and
    last changed) or `deadline` (an hour) |

    Comment lines (`: open`, `: tick`) keep the connection alive. Live streams are capped per
    organization
    and per server: past the cap the request is a 429 with `Retry-After`.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Follow a session live

     Server-Sent Events, polled every 2 s, for up to an hour; reconnect after `end`. Joins and uplinks
    since
    registration are replayed on connect.

    | event | data |
    |---|---|
    | `session` | the whole session object, whenever it changes |
    | `join` | `{devEui, time}` |
    | `uplink` | `{devEui, time, fPort, seq, rssi, snr, data, readings}`; `data` is the decoder's
    output, `readings` the canonical readings `[{quantity, channel, value, unit, field}]` |
    | `first_uplink` | `{devEui, time, secondsToFirstUplink}`, once |
    | `end` | `{reason}`: `failed`, `abandoned`, `live` (five minutes after the session went live and
    last changed) or `deadline` (an hour) |

    Comment lines (`: open`, `: tick`) keep the connection alive. Live streams are capped per
    organization
    and per server: past the cap the request is a 429 with `Retry-After`.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Follow a session live

     Server-Sent Events, polled every 2 s, for up to an hour; reconnect after `end`. Joins and uplinks
    since
    registration are replayed on connect.

    | event | data |
    |---|---|
    | `session` | the whole session object, whenever it changes |
    | `join` | `{devEui, time}` |
    | `uplink` | `{devEui, time, fPort, seq, rssi, snr, data, readings}`; `data` is the decoder's
    output, `readings` the canonical readings `[{quantity, channel, value, unit, field}]` |
    | `first_uplink` | `{devEui, time, secondsToFirstUplink}`, once |
    | `end` | `{reason}`: `failed`, `abandoned`, `live` (five minutes after the session went live and
    last changed) or `deadline` (an hour) |

    Comment lines (`: open`, `: tick`) keep the connection alive. Live streams are capped per
    organization
    and per server: past the cap the request is a 429 with `Retry-After`.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Follow a session live

     Server-Sent Events, polled every 2 s, for up to an hour; reconnect after `end`. Joins and uplinks
    since
    registration are replayed on connect.

    | event | data |
    |---|---|
    | `session` | the whole session object, whenever it changes |
    | `join` | `{devEui, time}` |
    | `uplink` | `{devEui, time, fPort, seq, rssi, snr, data, readings}`; `data` is the decoder's
    output, `readings` the canonical readings `[{quantity, channel, value, unit, field}]` |
    | `first_uplink` | `{devEui, time, secondsToFirstUplink}`, once |
    | `end` | `{reason}`: `failed`, `abandoned`, `live` (five minutes after the session went live and
    last changed) or `deadline` (an hour) |

    Comment lines (`: open`, `: tick`) keep the connection alive. Live streams are capped per
    organization
    and per server: past the cap the request is a 429 with `Retry-After`.

    Args:
        session_id (UUID):  Example: 7d2b0c4e-91a3-4f6b-8e2d-5c1a9b3f0e67.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
