from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    after: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(last_event_id, Unset):
        headers["Last-Event-ID"] = last_event_id

    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["after"] = after

    params["types"] = types

    params["subject"] = subject

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/events/stream",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | str | None:
    if response.status_code == 200:
        response_200 = response.text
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
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Stream the event log

     Server-Sent Events. Without a cursor the stream starts at the end of the log. To resume, send
    `Last-Event-ID` (EventSource does this itself) or `after`; the backlog comes first, then live
    events.

    - `retry: 3000` first: reconnect after 3 s.
    - `event: ready`, `id:` the starting cursor, data `{"cursor"}`: a position to resume from even if
    nothing happens.
    - Each event: an unnamed message (`EventSource.onmessage`), `id:` its cursor, `data:` the envelope.
    - `: keep-alive` comments while idle.
    - `event: error`, data `{"error"}`, then the stream ends. Reconnect.
    - `event: end` after an hour, `id:` the cursor reached, data `{"reason": "deadline"}`. Reconnect;
      EventSource resumes from that id.

    `types` and `subject` filter as on `GET /api/v1/events`. Events younger than 2 seconds are held
    back.
    Live streams are capped per organization (5) and per server: past the cap the request is a 429 with
    `Retry-After`.

    Args:
        after (str | Unset):
        types (str | Unset):
        subject (str | Unset):
        last_event_id (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        after=after,
        types=types,
        subject=subject,
        last_event_id=last_event_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Stream the event log

     Server-Sent Events. Without a cursor the stream starts at the end of the log. To resume, send
    `Last-Event-ID` (EventSource does this itself) or `after`; the backlog comes first, then live
    events.

    - `retry: 3000` first: reconnect after 3 s.
    - `event: ready`, `id:` the starting cursor, data `{"cursor"}`: a position to resume from even if
    nothing happens.
    - Each event: an unnamed message (`EventSource.onmessage`), `id:` its cursor, `data:` the envelope.
    - `: keep-alive` comments while idle.
    - `event: error`, data `{"error"}`, then the stream ends. Reconnect.
    - `event: end` after an hour, `id:` the cursor reached, data `{"reason": "deadline"}`. Reconnect;
      EventSource resumes from that id.

    `types` and `subject` filter as on `GET /api/v1/events`. Events younger than 2 seconds are held
    back.
    Live streams are capped per organization (5) and per server: past the cap the request is a 429 with
    `Retry-After`.

    Args:
        after (str | Unset):
        types (str | Unset):
        subject (str | Unset):
        last_event_id (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return sync_detailed(
        client=client,
        after=after,
        types=types,
        subject=subject,
        last_event_id=last_event_id,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Stream the event log

     Server-Sent Events. Without a cursor the stream starts at the end of the log. To resume, send
    `Last-Event-ID` (EventSource does this itself) or `after`; the backlog comes first, then live
    events.

    - `retry: 3000` first: reconnect after 3 s.
    - `event: ready`, `id:` the starting cursor, data `{"cursor"}`: a position to resume from even if
    nothing happens.
    - Each event: an unnamed message (`EventSource.onmessage`), `id:` its cursor, `data:` the envelope.
    - `: keep-alive` comments while idle.
    - `event: error`, data `{"error"}`, then the stream ends. Reconnect.
    - `event: end` after an hour, `id:` the cursor reached, data `{"reason": "deadline"}`. Reconnect;
      EventSource resumes from that id.

    `types` and `subject` filter as on `GET /api/v1/events`. Events younger than 2 seconds are held
    back.
    Live streams are capped per organization (5) and per server: past the cap the request is a 429 with
    `Retry-After`.

    Args:
        after (str | Unset):
        types (str | Unset):
        subject (str | Unset):
        last_event_id (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        after=after,
        types=types,
        subject=subject,
        last_event_id=last_event_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Stream the event log

     Server-Sent Events. Without a cursor the stream starts at the end of the log. To resume, send
    `Last-Event-ID` (EventSource does this itself) or `after`; the backlog comes first, then live
    events.

    - `retry: 3000` first: reconnect after 3 s.
    - `event: ready`, `id:` the starting cursor, data `{"cursor"}`: a position to resume from even if
    nothing happens.
    - Each event: an unnamed message (`EventSource.onmessage`), `id:` its cursor, `data:` the envelope.
    - `: keep-alive` comments while idle.
    - `event: error`, data `{"error"}`, then the stream ends. Reconnect.
    - `event: end` after an hour, `id:` the cursor reached, data `{"reason": "deadline"}`. Reconnect;
      EventSource resumes from that id.

    `types` and `subject` filter as on `GET /api/v1/events`. Events younger than 2 seconds are held
    back.
    Live streams are capped per organization (5) and per server: past the cap the request is a 429 with
    `Retry-After`.

    Args:
        after (str | Unset):
        types (str | Unset):
        subject (str | Unset):
        last_event_id (str | Unset):
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return (
        await asyncio_detailed(
            client=client,
            after=after,
            types=types,
            subject=subject,
            last_event_id=last_event_id,
            x_active_org=x_active_org,
        )
    ).parsed
