from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.event_page import EventPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    after: str | Unset = UNSET,
    before: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    params: dict[str, Any] = {}

    params["after"] = after

    params["before"] = before

    params["types"] = types

    params["subject"] = subject

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/events",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | EventPage | None:
    if response.status_code == 200:
        response_200 = EventPage.from_dict(response.json())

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
) -> Response[Error | EventPage]:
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
    before: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | EventPage]:
    """Page through the event log

     `after=<cursor>` pages forward, oldest first; with neither `after` nor `before` the log is read from
    its
    start. Send `next` as `after` next time: it is always set on a forward read, even when the page is
    empty.
    Forward reads hold back events younger than 2 seconds, so a cursor never skips one.

    `before=now` is the newest page, newest first; `before=<cursor>` pages back from there and `next` is
    null at the end. `after` and `before` together are a 400.

    Args:
        after (str | Unset):
        before (str | Unset):
        types (str | Unset):
        subject (str | Unset):
        limit (int | Unset):  Default: 100.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | EventPage]
    """

    kwargs = _get_kwargs(
        after=after,
        before=before,
        types=types,
        subject=subject,
        limit=limit,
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
    before: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> Error | EventPage | None:
    """Page through the event log

     `after=<cursor>` pages forward, oldest first; with neither `after` nor `before` the log is read from
    its
    start. Send `next` as `after` next time: it is always set on a forward read, even when the page is
    empty.
    Forward reads hold back events younger than 2 seconds, so a cursor never skips one.

    `before=now` is the newest page, newest first; `before=<cursor>` pages back from there and `next` is
    null at the end. `after` and `before` together are a 400.

    Args:
        after (str | Unset):
        before (str | Unset):
        types (str | Unset):
        subject (str | Unset):
        limit (int | Unset):  Default: 100.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | EventPage
    """

    return sync_detailed(
        client=client,
        after=after,
        before=before,
        types=types,
        subject=subject,
        limit=limit,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    before: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | EventPage]:
    """Page through the event log

     `after=<cursor>` pages forward, oldest first; with neither `after` nor `before` the log is read from
    its
    start. Send `next` as `after` next time: it is always set on a forward read, even when the page is
    empty.
    Forward reads hold back events younger than 2 seconds, so a cursor never skips one.

    `before=now` is the newest page, newest first; `before=<cursor>` pages back from there and `next` is
    null at the end. `after` and `before` together are a 400.

    Args:
        after (str | Unset):
        before (str | Unset):
        types (str | Unset):
        subject (str | Unset):
        limit (int | Unset):  Default: 100.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | EventPage]
    """

    kwargs = _get_kwargs(
        after=after,
        before=before,
        types=types,
        subject=subject,
        limit=limit,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    before: str | Unset = UNSET,
    types: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    limit: int | Unset = 100,
    x_active_org: str | Unset = UNSET,
) -> Error | EventPage | None:
    """Page through the event log

     `after=<cursor>` pages forward, oldest first; with neither `after` nor `before` the log is read from
    its
    start. Send `next` as `after` next time: it is always set on a forward read, even when the page is
    empty.
    Forward reads hold back events younger than 2 seconds, so a cursor never skips one.

    `before=now` is the newest page, newest first; `before=<cursor>` pages back from there and `next` is
    null at the end. `after` and `before` together are a 400.

    Args:
        after (str | Unset):
        before (str | Unset):
        types (str | Unset):
        subject (str | Unset):
        limit (int | Unset):  Default: 100.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | EventPage
    """

    return (
        await asyncio_detailed(
            client=client,
            after=after,
            before=before,
            types=types,
            subject=subject,
            limit=limit,
            x_active_org=x_active_org,
        )
    ).parsed
