from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.assistant_message import AssistantMessage
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    thread_id: UUID,
    *,
    body: AssistantMessage,
    x_active_org: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_active_org, Unset):
        headers["X-Active-Org"] = x_active_org

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agent/threads/{thread_id}/messages".format(
            thread_id=quote(str(thread_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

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
    thread_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AssistantMessage,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Send a message and stream the answer

     Starts a run that acts with the caller's own credential and streams it as Server-Sent Events. The
    run
    does not depend on the connection: drop it and the run finishes and is stored.

    Writes wait for approval unless `autoApproveWrites`. Destructive calls, and calls that send data out
    of the
    organization (`create_webhook`, `invite_member`), always wait. A message sent
    while a run awaits approval declines its pending actions. 409 while a run in the thread is still
    going.

    | event | data |
    |---|---|
    | `run` | `{runId, threadId, status}`, first |
    | `text` | `{delta}`, assistant Markdown |
    | `thinking` | `{delta}`, thinking summary |
    | `tool_start` | `{id, name}`, as the model begins a tool call |
    | `tool_input` | `{id, delta}`, the next piece of that call's input as JSON text, while it is
    written |
    | `tool_call` | `{id, name, input, class}`; `class` is `read`, `write` or `destructive` |
    | `tool_result` | `{id, name, isError, summary, truncated}` |
    | `approval_required` | `{runId, approvals: [Approval]}`; answer with `POST
    /api/v1/agent/runs/{runId}/approvals` |
    | `usage` | `{inputTokens, outputTokens, cacheReadTokens, cacheWriteTokens}`, run totals so far |
    | `done` | `{runId, status, stopReason}`, last |
    | `error` | `{error}`, followed by `done` |

    Text after a `tool_result` starts a new assistant turn. After `done`, read the thread for the
    canonical transcript.
    `: ping` comments arrive every 15 s of silence.

    Args:
        thread_id (UUID):  Example: 5a7c9e1b-2d4f-4a6c-8e0b-1d3f5a7c9e2b.
        x_active_org (str | Unset):  Example: usc.
        body (AssistantMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        thread_id=thread_id,
        body=body,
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
    body: AssistantMessage,
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Send a message and stream the answer

     Starts a run that acts with the caller's own credential and streams it as Server-Sent Events. The
    run
    does not depend on the connection: drop it and the run finishes and is stored.

    Writes wait for approval unless `autoApproveWrites`. Destructive calls, and calls that send data out
    of the
    organization (`create_webhook`, `invite_member`), always wait. A message sent
    while a run awaits approval declines its pending actions. 409 while a run in the thread is still
    going.

    | event | data |
    |---|---|
    | `run` | `{runId, threadId, status}`, first |
    | `text` | `{delta}`, assistant Markdown |
    | `thinking` | `{delta}`, thinking summary |
    | `tool_start` | `{id, name}`, as the model begins a tool call |
    | `tool_input` | `{id, delta}`, the next piece of that call's input as JSON text, while it is
    written |
    | `tool_call` | `{id, name, input, class}`; `class` is `read`, `write` or `destructive` |
    | `tool_result` | `{id, name, isError, summary, truncated}` |
    | `approval_required` | `{runId, approvals: [Approval]}`; answer with `POST
    /api/v1/agent/runs/{runId}/approvals` |
    | `usage` | `{inputTokens, outputTokens, cacheReadTokens, cacheWriteTokens}`, run totals so far |
    | `done` | `{runId, status, stopReason}`, last |
    | `error` | `{error}`, followed by `done` |

    Text after a `tool_result` starts a new assistant turn. After `done`, read the thread for the
    canonical transcript.
    `: ping` comments arrive every 15 s of silence.

    Args:
        thread_id (UUID):  Example: 5a7c9e1b-2d4f-4a6c-8e0b-1d3f5a7c9e2b.
        x_active_org (str | Unset):  Example: usc.
        body (AssistantMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return sync_detailed(
        thread_id=thread_id,
        client=client,
        body=body,
        x_active_org=x_active_org,
    ).parsed


async def asyncio_detailed(
    thread_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AssistantMessage,
    x_active_org: str | Unset = UNSET,
) -> Response[Error | str]:
    """Send a message and stream the answer

     Starts a run that acts with the caller's own credential and streams it as Server-Sent Events. The
    run
    does not depend on the connection: drop it and the run finishes and is stored.

    Writes wait for approval unless `autoApproveWrites`. Destructive calls, and calls that send data out
    of the
    organization (`create_webhook`, `invite_member`), always wait. A message sent
    while a run awaits approval declines its pending actions. 409 while a run in the thread is still
    going.

    | event | data |
    |---|---|
    | `run` | `{runId, threadId, status}`, first |
    | `text` | `{delta}`, assistant Markdown |
    | `thinking` | `{delta}`, thinking summary |
    | `tool_start` | `{id, name}`, as the model begins a tool call |
    | `tool_input` | `{id, delta}`, the next piece of that call's input as JSON text, while it is
    written |
    | `tool_call` | `{id, name, input, class}`; `class` is `read`, `write` or `destructive` |
    | `tool_result` | `{id, name, isError, summary, truncated}` |
    | `approval_required` | `{runId, approvals: [Approval]}`; answer with `POST
    /api/v1/agent/runs/{runId}/approvals` |
    | `usage` | `{inputTokens, outputTokens, cacheReadTokens, cacheWriteTokens}`, run totals so far |
    | `done` | `{runId, status, stopReason}`, last |
    | `error` | `{error}`, followed by `done` |

    Text after a `tool_result` starts a new assistant turn. After `done`, read the thread for the
    canonical transcript.
    `: ping` comments arrive every 15 s of silence.

    Args:
        thread_id (UUID):  Example: 5a7c9e1b-2d4f-4a6c-8e0b-1d3f5a7c9e2b.
        x_active_org (str | Unset):  Example: usc.
        body (AssistantMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        thread_id=thread_id,
        body=body,
        x_active_org=x_active_org,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    thread_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AssistantMessage,
    x_active_org: str | Unset = UNSET,
) -> Error | str | None:
    """Send a message and stream the answer

     Starts a run that acts with the caller's own credential and streams it as Server-Sent Events. The
    run
    does not depend on the connection: drop it and the run finishes and is stored.

    Writes wait for approval unless `autoApproveWrites`. Destructive calls, and calls that send data out
    of the
    organization (`create_webhook`, `invite_member`), always wait. A message sent
    while a run awaits approval declines its pending actions. 409 while a run in the thread is still
    going.

    | event | data |
    |---|---|
    | `run` | `{runId, threadId, status}`, first |
    | `text` | `{delta}`, assistant Markdown |
    | `thinking` | `{delta}`, thinking summary |
    | `tool_start` | `{id, name}`, as the model begins a tool call |
    | `tool_input` | `{id, delta}`, the next piece of that call's input as JSON text, while it is
    written |
    | `tool_call` | `{id, name, input, class}`; `class` is `read`, `write` or `destructive` |
    | `tool_result` | `{id, name, isError, summary, truncated}` |
    | `approval_required` | `{runId, approvals: [Approval]}`; answer with `POST
    /api/v1/agent/runs/{runId}/approvals` |
    | `usage` | `{inputTokens, outputTokens, cacheReadTokens, cacheWriteTokens}`, run totals so far |
    | `done` | `{runId, status, stopReason}`, last |
    | `error` | `{error}`, followed by `done` |

    Text after a `tool_result` starts a new assistant turn. After `done`, read the thread for the
    canonical transcript.
    `: ping` comments arrive every 15 s of silence.

    Args:
        thread_id (UUID):  Example: 5a7c9e1b-2d4f-4a6c-8e0b-1d3f5a7c9e2b.
        x_active_org (str | Unset):  Example: usc.
        body (AssistantMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return (
        await asyncio_detailed(
            thread_id=thread_id,
            client=client,
            body=body,
            x_active_org=x_active_org,
        )
    ).parsed
