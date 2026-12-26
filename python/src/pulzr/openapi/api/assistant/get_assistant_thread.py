from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.thread_detail import ThreadDetail
from ...types import UNSET, Response, Unset


def _get_kwargs(
    thread_id: UUID,
    *,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agent/threads/{thread_id}".format(
            thread_id=quote(str(thread_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ThreadDetail | None:
    if response.status_code == 200:
        response_200 = ThreadDetail.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ThreadDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    thread_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ThreadDetail]:
    """A conversation and its transcript

     `messages` are Anthropic content blocks stored verbatim. A user text block starting `<page_context>`
    is
    machine context. `tool_result` blocks live in user messages; match them to `tool_use` by id.
    `pending` is the run waiting for approval, if any.

    Args:
        thread_id (UUID):  Example: 5a7c9e1b-2d4f-4a6c-8e0b-1d3f5a7c9e2b.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ThreadDetail]
    """

    kwargs = _get_kwargs(
        thread_id=thread_id,
        x_active_org=x_active_org,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    thread_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ThreadDetail | None:
    """A conversation and its transcript

     `messages` are Anthropic content blocks stored verbatim. A user text block starting `<page_context>`
    is
    machine context. `tool_result` blocks live in user messages; match them to `tool_use` by id.
    `pending` is the run waiting for approval, if any.

    Args:
        thread_id (UUID):  Example: 5a7c9e1b-2d4f-4a6c-8e0b-1d3f5a7c9e2b.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ThreadDetail
    """

    return sync_detailed(
        thread_id=thread_id,
        client=client,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    thread_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | ThreadDetail]:
    """A conversation and its transcript

     `messages` are Anthropic content blocks stored verbatim. A user text block starting `<page_context>`
    is
    machine context. `tool_result` blocks live in user messages; match them to `tool_use` by id.
    `pending` is the run waiting for approval, if any.

    Args:
        thread_id (UUID):  Example: 5a7c9e1b-2d4f-4a6c-8e0b-1d3f5a7c9e2b.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ThreadDetail]
    """

    kwargs = _get_kwargs(
        thread_id=thread_id,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    thread_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_active_org: str | Unset = UNSET,
) -> Error | ThreadDetail | None:
    """A conversation and its transcript

     `messages` are Anthropic content blocks stored verbatim. A user text block starting `<page_context>`
    is
    machine context. `tool_result` blocks live in user messages; match them to `tool_use` by id.
    `pending` is the run waiting for approval, if any.

    Args:
        thread_id (UUID):  Example: 5a7c9e1b-2d4f-4a6c-8e0b-1d3f5a7c9e2b.
        x_active_org (str | Unset):  Example: usc.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ThreadDetail
    """

    return (
        await asyncio_detailed(
            thread_id=thread_id,
            client=client,
            x_active_org=x_active_org,
        )
    ).parsed
